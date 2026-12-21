import pytest

from pydantic import ValidationError
from models.create_inside_humidity_dto import CreateInsideHumidityDto


#test för att verifiera att dto accepterar en giltig mätning
def test_valid_humidity_dto_is_accepted():
    # Arrange
    humidity_data = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act
    humidity_dto = CreateInsideHumidityDto.model_validate(humidity_data)

    # Assert
    assert humidity_dto.device_id == "humidity-inside-01"
    assert humidity_dto.measurement_type == "humidity"
    assert humidity_dto.location == "inside"
    assert humidity_dto.value == 45.5
    assert humidity_dto.unit == "%"
    assert humidity_dto.timestamp.isoformat() == "2026-12-21T08:15:00+01:00"

#test för att verifiera att dto avvisar data där device id saknas
def test_humidity_dto_rejects_missing_device_id():
    # Arrange
    humidity_data = {
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act och Assert
    # Förväntar oss att Pydantic kastar ValidationError när deviceId saknas
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar ett tomt device id
def test_humidity_dto_rejects_empty_device_id():
    # Arrange
    humidity_data = {
        "deviceId": "",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar device id med enbart blanksteg
def test_humidity_dto_rejects_whitespace_device_id():
    # Arrange
    humidity_data = {
        "deviceId": "   ",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar negativ luftfuktighet
def test_humidity_dto_rejects_negative_value():
    # Arrange
    humidity_data = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": -1.0,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar luftfuktighet över 100
def test_humidity_dto_rejects_value_above_100():
    # Arrange
    humidity_data = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 101.0,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar felaktig unit
def test_humidity_dto_rejects_invalid_unit():
    # Arrange
    humidity_data = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "°C",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar felaktig measurement type
def test_humidity_dto_rejects_invalid_measurement_type():
    # Arrange
    humidity_data = {
        "deviceId": "humidity-inside-01",
        "type": "temperature",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar timestamp utan tidszon
def test_humidity_dto_rejects_timestamp_without_timezone():
    # Arrange
    humidity_data = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar timestamp med felaktigt format
def test_humidity_dto_rejects_invalid_timestamp_format():
    # Arrange
    humidity_data = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "not-a-timestamp"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar NaN som mätvärde
def test_humidity_dto_rejects_nan_value():
    # Arrange
    humidity_data = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": float("nan"),
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act och Assert
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate(humidity_data)

#test för att verifiera att dto avvisar inf tal
def test_humidity_dto_rejects_positive_infinity():
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate({
            "deviceId": "humidity-inside-01",
            "type": "humidity",
            "location": "inside",
            "value": float("inf"),
            "unit": "%",
            "timestamp": "2026-12-15T08:15:00+01:00"
        })

# test för att verifiera att dto avvisar -inf
def test_humidity_dto_rejects_negative_infinity():
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate({
            "deviceId": "humidity-inside-01",
            "type": "humidity",
            "location": "inside",
            "value": float("-inf"),
            "unit": "%",
            "timestamp": "2026-12-15T08:15:00+01:00"
        })

# test för att verifiera att dto avvisar location som bara innehåller blanksteg
def test_humidity_dto_rejects_blank_location():
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate({
            "deviceId": "humidity-inside-01",
            "type": "humidity",
            "location": "   ",
            "value": 45.5,
            "unit": "%",
            "timestamp": "2026-12-15T08:15:00+01:00"
        })

#test för att verifiera att det lägsta värdet i value tillåts. alltså 0
def test_humidity_dto_accepts_zero_value():
    dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 0,
        "unit": "%",
        "timestamp": "2026-12-15T08:15:00+01:00"
    })

    assert dto.value == 0

#test för att verifiera att det högsta värdet i value tillåts. alltså 100
def test_humidity_dto_accepts_hundred_value():
    dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 100,
        "unit": "%",
        "timestamp": "2026-12-15T08:15:00+01:00"
    })

    assert dto.value == 100

# test för att verifiera att dto avvisar ifall det obligatoriska värdet value saknas
def test_humidity_dto_rejects_missing_value():
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate({
            "deviceId": "humidity-inside-01",
            "type": "humidity",
            "location": "inside",
            "unit": "%",
            "timestamp": "2026-12-15T08:15:00+01:00"
        })

#test för att verifiera att dto avvisar ifall timestamp saknas
def test_humidity_dto_rejects_missing_timestamp():
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate({
            "deviceId": "humidity-inside-01",
            "type": "humidity",
            "location": "inside",
            "value": 45.5,
            "unit": "%"
        })

#test för att verifiera att dto avvisar om device id enbart innehåller tab tecken.
def test_humidity_dto_rejects_tab_only_device_id():
    with pytest.raises(ValidationError):
        CreateInsideHumidityDto.model_validate({
            "deviceId": "\t",
            "type": "humidity",
            "location": "inside",
            "value": 45.5,
            "unit": "%",
            "timestamp": "2026-12-15T08:15:00+01:00"
        })