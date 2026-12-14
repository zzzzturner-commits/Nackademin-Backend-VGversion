from models.create_inside_humidity_dto import CreateInsideHumidityDto


# Giltig mätning
measurement = CreateInsideHumidityDto(
    deviceId="humidity-inside-01",
    type="humidity",
    location="inside",
    value=45.5,
    unit="%",
    timestamp="2026-12-04T08:15:00"
)

print(measurement)