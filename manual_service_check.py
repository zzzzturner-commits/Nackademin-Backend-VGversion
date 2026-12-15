from models.create_inside_humidity_dto import CreateInsideHumidityDto
from models.result_status_http import ResultStatusHTTP
from repositorys.inside_humidity_repository import InsideHumidityRepository
from services.inside_humidity_service import InsideHumidityService


# Skapar Repository och Service.
repository = InsideHumidityRepository()
service = InsideHumidityService(repository)


# Skapar en giltig DTO med information om en luftfuktighetsmätning.
humidity_dto = CreateInsideHumidityDto.model_validate({
    "deviceId": "humidity-inside-01",
    "type": "humidity",
    "location": "inside",
    "value": 45.5,
    "unit": "%",
    "timestamp": "2026-12-15T08:15:00+01:00"
})


# Skickar DTO:n till Service för validering och lagring.
result = service.save_humidity(humidity_dto)


# Kontrollerar att mätningen har skapats.
assert result.status == ResultStatusHTTP.CREATED

# Kontrollerar att resultatet innehåller en mätning.
assert result.measurement is not None

# Kontrollerar att Repository innehåller en sparad mätning.
assert len(service.get_all_humidity()) == 1

# Kontrollerar att den senaste mätningen är samma som den vi skapade.
assert service.get_latest_humidity() == result.measurement


print("Alla kontroller godkändes!")
print("Status:", result.status)
print("Sparad mätning:", result.measurement)

# Sparar referensen till den senaste giltiga mätningen.
latest_valid_measurement = service.get_latest_humidity()


# Skapar en DTO med ett ogiltigt luftfuktighetsvärde.
invalid_humidity_dto = CreateInsideHumidityDto.model_construct(
    device_id="humidity-inside-02",
    measurement_type="humidity",
    location="inside",
    value=120.0,
    unit="%",
    timestamp=humidity_dto.timestamp
)


# Skickar den ogiltiga DTO:n till Service.
invalid_result = service.save_humidity(invalid_humidity_dto)


# Kontrollerar att Service avvisar mätningen.
assert invalid_result.status == ResultStatusHTTP.INVALID

# Kontrollerar att den ogiltiga mätningen inte har sparats.
assert len(service.get_all_humidity()) == 1

# Kontrollerar att den senaste giltiga mätningen fortfarande är densamma.
assert service.get_latest_humidity() == latest_valid_measurement


print("Testet för ogiltig mätning godkändes!")