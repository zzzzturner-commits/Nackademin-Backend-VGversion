from datetime import datetime
from math import isfinite

from models.create_humidity_result import CreateHumidityResult
from models.create_inside_humidity_dto import CreateInsideHumidityDto
from models.inside_humidity_model import InsideHumidityModel
from repositorys.inside_humidity_repository import InsideHumidityRepository
from models.result_status_http import ResultStatusHTTP

class InsideHumidityService:
    def __init__(self, repository: InsideHumidityRepository):
        #repositoryt skickas in som ett beroende
        self._repository = repository

    def save_humidity(self, inside_humidity_dto: CreateInsideHumidityDto) -> CreateHumidityResult:

        # Validering av inkommande information

        # kontrollerar att device_id inte är tomt eller enbart innehåller mellanslag
        if not inside_humidity_dto.device_id.strip():
            return CreateHumidityResult(
                status = ResultStatusHTTP.INVALID
                )
        #kontrollerar att mätningsgruppen är "humidity"
        if inside_humidity_dto.measurement_type != "humidity":
            return CreateHumidityResult(
                status = ResultStatusHTTP.INVALID
                )

        # kontrollerar att mätningen kommer från rätt plats, i det här fallet "inside"
        if inside_humidity_dto.location != "inside":
            return CreateHumidityResult(
                status = ResultStatusHTTP.INVALID
            )

        # kontrollerar att mätvärdet är ett ändligt tal och inte av typen NaN, infinity eller -infinity
        if not isfinite(inside_humidity_dto.value):
            return CreateHumidityResult(
                status = ResultStatusHTTP.INVALID
            )

        # kontrollerar att mätningen ligger inom det tillåtna intervallet 0 - 100 (chained comparison)
        if not 0 <= inside_humidity_dto.value <= 100:
            return CreateHumidityResult(
                status = ResultStatusHTTP.INVALID
            )

        # kontrollerar att mätvärdet är av rätt enhet, i detta fall "%"
        if inside_humidity_dto.unit != "%":
            return CreateHumidityResult(
                status = ResultStatusHTTP.INVALID
            )

        # hämtar tidsstämpeln från dton
        timestamp = inside_humidity_dto.timestamp

        # kontrollerar att timestamp är ett datetime objekt och att den innehåller information om tidszon
        if (
            not isinstance(timestamp, datetime)
            or timestamp.tzinfo is None
            or timestamp.utcoffset() is None
        ):
            return CreateHumidityResult(
                status=ResultStatusHTTP.INVALID
                )

        # skapar en intern model från den validerade DTO:n.
        humidity_model = InsideHumidityModel(
            device_id = inside_humidity_dto.device_id.strip(),
            measurement_type = inside_humidity_dto.measurement_type.strip(),
            location = inside_humidity_dto.location.strip(),
            value = inside_humidity_dto.value,
            unit = inside_humidity_dto.unit,
            timestamp = timestamp
        )

        # skickar modellen till repositoryt för lagring
        self._repository.add_humidity(humidity_model)

        #returnerar resultatet av operationen.
        return CreateHumidityResult(
            status = ResultStatusHTTP.CREATED,
            measurement = humidity_model
        )
    def get_all_humidity(self) -> list[InsideHumidityModel]:
        # hämtar samtliga sparade mätningar
        return self._repository.get_all_humidity()

    def get_latest_humidity(self) -> InsideHumidityModel | None:
        #hämtar den senast sparade mätningen
        return self._repository.get_latest_humidity()