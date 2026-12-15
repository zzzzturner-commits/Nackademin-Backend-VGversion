from fastapi import APIRouter, Depends, HTTPException, status
#APIRouter används för att samla endpoints som hör till samma funktionalitet
#Depends är fastapis dependency injection
#HTTPException används för att skicka HTTP-fel till klienten, samma som sak som app.UseHttpsRedirection(); i c# om jag inte förstått det fel
from models.create_inside_humidity_dto import CreateInsideHumidityDto
from models.result_status_http import ResultStatusHTTP
from repositorys.inside_humidity_repository import InsideHumidityRepository
from services.inside_humidity_service import InsideHumidityService

#skapar repository och service.
# service får repository som ett beroende
repository = InsideHumidityRepository()
service = InsideHumidityService(InsideHumidityRepository)

#skapar en router för luftfuktighetsfunktionerna
# router används för att samla endpoints som hör till samma funktionalitet.
router = APIRouter(prefix = "/humidity", tags = ["Inside Humidity"])

def get_humidity_service() -> InsideHumidityService:
    # returnerar service som används av endpoints
    return service

@router.post("", status_code = status.HTTP_201_Created)
def save_humidity(
    humidity_dto: CreateInsideHumidityDto,
    #Fastapis dependency injection. Fastapi anropar funktionen get humidity service ock skickar service objektet till endpointen
    # gör det tydligen även enklare att byta ut service när api tester skrivs
    humidity_service: InsideHumidityService = Depends(get_humidity_service)
):
  
    #skickar dton till service för validering och lagring
    result = humidity_service.save_humidity(humidity_dto)

    #kontrollerar om service avvisar mätningen
    if result.status == ResultStatusHTTP.INVALID:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Invalid humidity measurement"
        )

    # returnerar den skapade mätningen
    return result.measurement

@router.get("/latest")
def get_latest_humidity(
    humidity_service: InsideHumidityService = Depends(get_humidity_service)
):

    #hämtar den senaste mätningen från service
    humidity = humidity_service.get_latest_humidity()

    #returnerar 404 om det inte finns någon sparad mätning
    if humidity is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "No humidity measurment found"
        )

    return humidity