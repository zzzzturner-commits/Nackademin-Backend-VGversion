#from models.create_inside_humidity_dto import CreateInsideHumidityDto
from models.inside_humidity_model import InsideHumidityModel

# Giltig mätning
#measurement = CreateInsideHumidityDto(
#    deviceId="humidity-inside-01",
#    type="humidity",
#    location="inside",
#    value=45.5,
#    unit="%",
#    timestamp="2026-12-04T08:15:00"
#)

#print(measurement)

measurement_model = InsideHumidityModel(
    device_id="humidity-inside-01",
    measurement_type="humidity",
    location="inside",
    value=45.5,
    unit="%",
    timestamp=measurement.timestamp
)

print(measurement_model)