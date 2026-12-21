from models.create_inside_humidity_dto import CreateInsideHumidityDto
from models.result_status_http import ResultStatusHTTP


#test av service utan att gå via FastAPI eller Swagger. Enhetstest av servicens logik
def test_valid_humidity_is_saved(humidity_service):
    #arrange skapa en giltig mätning
    humidity_dto = CreateInsideHumidityDto.model_validate({
        "deviceId" : "humidity-inside-01",
        "type" : "humidity",
        "location" : "inside",
        "value" : 45.5,
        "unit" : "%",
        "timestamp" : "2026-12-21T08:15:00+01:00"
    })

    #act skicka mätningen till service
    result = humidity_service.save_humidity(humidity_dto)


    #assert kontrollera att mätningen accepterades
    assert result.status == ResultStatusHTTP.CREATED

    # kontrollera att mätningen returnerades
    assert result.measurement is not None
    assert result.measurement.value == 45.5

    #kontrollera att samtliga fält har rätt värden
    assert result.measurement.device_id == "humidity-inside-01"
    assert result.measurement.measurement_type == "humidity"
    assert result.measurement.location == "inside"
    assert result.measurement.unit == "%"
    assert result.measurement.timestamp == humidity_dto.timestamp

    #kontrollera att mätningen sparades
    assert humidity_service.get_latest_humidity() == result.measurement

# Test för att verifiera att en ogiltig mätning avvisas och inte påverkar den senast sparade giltiga mätningen
def test_invalid_humidity_is_rejected_and_latest_is_unchanged(humidity_service):

    #arrange skapa en giltig mätning och spara den
    valid_humidity_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    humidity_service.save_humidity(valid_humidity_dto)

    # spara den senast giltiga mätningen för jämförelse
    latest_valid_measurement = humidity_service.get_latest_humidity()


    #act skapar en ogiltig mätning med ett värde som är över den tillåtna gränsen
    # viktigt! model.construct används här för att förbigå dto valideringen för att testa så att servicens validering fungerar
    invalid_humidity_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-02",
        measurement_type="humidity",
        location="inside",
        value=120.0,
        unit="%",
        timestamp=valid_humidity_dto.timestamp
    )

    result = humidity_service.save_humidity(invalid_humidity_dto)

    #assert
    #kontrollera att den ogiltiga mätningen avvisas
    assert result.status == ResultStatusHTTP.INVALID

    #kontrollera att den tidigare giltiga mätningen fortfarande är den senaste
    assert humidity_service.get_latest_humidity() == latest_valid_measurement

    # kontrollera att ingen ny mätning sparats
    assert len(humidity_service.get_all_humidity()) == 1


# Test för att verifiera att Service avvisar en mätning med felaktig location
def test_invalid_location_is_rejected(humidity_service):

    # arrange
    # skapar först en giltig DTO för att få en korrekt timestamp
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # skapar en DTO med felaktig location.
    # model_construct() kringgår Pydantics validering så att Service testas direkt.
    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-01",
        measurement_type="humidity",
        location="outside",
        value=45.5,
        unit="%",
        timestamp=valid_dto.timestamp
    )

    # act
    result = humidity_service.save_humidity(invalid_dto)

    # assert
    # kontrollerar att Service avvisar mätningen
    assert result.status == ResultStatusHTTP.INVALID

    # kontrollerar att ingen mätning returneras
    assert result.measurement is None

    # kontrollerar att mätningen inte sparades i Repository
    assert humidity_service.get_latest_humidity() is None

# Test för att verifiera att Service avvisar felaktig enhet
def test_invalid_unit_is_rejected(humidity_service):

    # Arrange
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-01",
        measurement_type="humidity",
        location="inside",
        value=45.5,
        unit="°C",
        timestamp=valid_dto.timestamp
    )

    # Act
    result = humidity_service.save_humidity(invalid_dto)

    # Assert
    assert result.status == ResultStatusHTTP.INVALID
    assert result.measurement is None
    assert humidity_service.get_latest_humidity() is None


# Test för att verifiera att Service avvisar felaktig mättyp
def test_invalid_measurement_type_is_rejected(humidity_service):

    # Arrange
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-01",
        measurement_type="temperature",
        location="inside",
        value=45.5,
        unit="%",
        timestamp=valid_dto.timestamp
    )

    # Act
    result = humidity_service.save_humidity(invalid_dto)

    # Assert
    assert result.status == ResultStatusHTTP.INVALID
    assert result.measurement is None
    assert humidity_service.get_latest_humidity() is None

# test för att verifiera att serviec avvisar timestamp utan tidszon
def test_timestamp_without_timezone_is_rejected(humidity_service):

    # arrange
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # skapar en dto med timestamp utan tidszon.
    # model_construct() kringgår pydantics validering så att service testas direkt.
    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-01",
        measurement_type="humidity",
        location="inside",
        value=45.5,
        unit="%",
        timestamp=valid_dto.timestamp.replace(tzinfo=None)
    )

    # act
    result = humidity_service.save_humidity(invalid_dto)

    # assert
    # kontrollerar att service avvisar mätningen
    assert result.status == ResultStatusHTTP.INVALID

    # kontrollerar att ingen mätning returneras
    assert result.measurement is None

    # kontrollerar att mätningen inte sparades i Repository
    assert humidity_service.get_latest_humidity() is None

# test för att verifiera att service avvisar device id som bara innehåller blanksteg
def test_blank_device_id_is_rejected(humidity_service):
    # arrange
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # skapar en DTO med device_id som bara innehåller blanksteg.
    # model_construct() kringgår pydantics validering så att service testas direkt.
    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="   ",
        measurement_type="humidity",
        location="inside",
        value=45.5,
        unit="%",
        timestamp=valid_dto.timestamp
    )

    # act
    result = humidity_service.save_humidity(invalid_dto)

    # assert
    assert result.status == ResultStatusHTTP.INVALID
    assert result.measurement is None
    assert humidity_service.get_latest_humidity() is None

# test för att verifiera att service avvisar ett icke finit värde
def test_non_finit_humidity_value_is_rejected(humidity_service):
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # Skapar en DTO med NaN som mätvärde.
    # model_construct() kringgår Pydantics validering så att Service testas direkt.
    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-02",
        measurement_type="humidity",
        location="inside",
        value=float("nan"),
        unit="%",
        timestamp=valid_dto.timestamp
    )

    # Act
    result = humidity_service.save_humidity(invalid_dto)

    # Assert
    assert result.status == ResultStatusHTTP.INVALID
    assert result.measurement is None
    assert humidity_service.get_latest_humidity() is None

#test för att verifiera att service accepterar den lägsta tillåtna luftfuktigheten. alltså 0
def test_zero_humidity_is_accepted(humidity_service):
    # Arrange
    humidity_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 0,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # Act
    result = humidity_service.save_humidity(humidity_dto)

    # Assert
    assert result.status == ResultStatusHTTP.CREATED
    assert result.measurement is not None
    assert result.measurement.value == 0
    assert humidity_service.get_latest_humidity() == result.measurement

#test för att verifiera att service accepterar den högsta tillåtna luftfuktigheten. alltså 100
def test_hundred_humidity_is_accepted(humidity_service):
    # Arrange
    humidity_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 100,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # Act
    result = humidity_service.save_humidity(humidity_dto)

    # Assert
    assert result.status == ResultStatusHTTP.CREATED
    assert result.measurement is not None
    assert result.measurement.value == 100
    assert humidity_service.get_latest_humidity() == result.measurement

# test för att verifiera att service avvisar negativ luftfuktighet
def test_negative_humidity_is_rejected(humidity_service):
    # Arrange
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # Skapar en DTO med negativt värde.
    # model_construct() kringgår Pydantics validering så att Service testas direkt.
    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-02",
        measurement_type="humidity",
        location="inside",
        value=-1.0,
        unit="%",
        timestamp=valid_dto.timestamp
    )

    # Act
    result = humidity_service.save_humidity(invalid_dto)

    # Assert
    # Kontrollerar att Service avvisar mätningen
    assert result.status == ResultStatusHTTP.INVALID

    # Kontrollerar att ingen mätning returneras
    assert result.measurement is None

    # Kontrollerar att ingen mätning sparades
    assert humidity_service.get_latest_humidity() is None

# test för att verifiera att service avvisar positiv oändlighet
def test_positive_infinity_humidity_is_rejected(humidity_service):

    # Arrange
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # Skapar en DTO med positiv oändlighet.
    # model_construct() kringgår Pydantics validering så att Service testas direkt.
    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-02",
        measurement_type="humidity",
        location="inside",
        value=float("inf"),
        unit="%",
        timestamp=valid_dto.timestamp
    )

    # Act
    result = humidity_service.save_humidity(invalid_dto)

    # Assert
    assert result.status == ResultStatusHTTP.INVALID
    assert result.measurement is None
    assert humidity_service.get_latest_humidity() is None

# Test för att verifiera att Service avvisar negativ oändlighet
def test_negative_infinity_humidity_is_rejected(humidity_service):

    # Arrange
    valid_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # Skapar en DTO med negativ oändlighet.
    # model_construct() kringgår Pydantics validering så att Service testas direkt.
    invalid_dto = CreateInsideHumidityDto.model_construct(
        device_id="humidity-inside-02",
        measurement_type="humidity",
        location="inside",
        value=float("-inf"),
        unit="%",
        timestamp=valid_dto.timestamp
    )

    # Act
    result = humidity_service.save_humidity(invalid_dto)

    # Assert
    assert result.status == ResultStatusHTTP.INVALID
    assert result.measurement is None
    assert humidity_service.get_latest_humidity() is None

# test för att verifiera att service accepterar ett giltigt decimalt värde
def test_decimal_humidity_is_accepted(humidity_service):
    # Arrange
    humidity_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 0.1,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # Act
    result = humidity_service.save_humidity(humidity_dto)

    # Assert
    assert result.status == ResultStatusHTTP.CREATED
    assert result.measurement is not None
    assert result.measurement.value == 0.1
    assert humidity_service.get_latest_humidity() == result.measurement

#test för att verifiera att service accepterar olika giltiga device id
def test_different_valid_device_id_is_accepted(humidity_service):
    # Arrange
    humidity_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "sensor-bedroom-02",
        "type": "humidity",
        "location": "inside",
        "value": 55.0,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    # Act
    result = humidity_service.save_humidity(humidity_dto)

    # Assert
    assert result.status == ResultStatusHTTP.CREATED
    assert result.measurement is not None
    assert result.measurement.device_id == "sensor-bedroom-02"
    assert humidity_service.get_latest_humidity() == result.measurement

#test för att verifiera att den senaste giltiga sparade mätningen är den senaste, latest.
def test_latest_humidity_is_updated_after_new_valid_measurement(humidity_service):    
    # Arrange
    first_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    })

    second_dto = CreateInsideHumidityDto.model_validate({
        "deviceId": "humidity-inside-02",
        "type": "humidity",
        "location": "inside",
        "value": 52.3,
        "unit": "%",
        "timestamp": "2026-12-21T08:18:00+01:00"
    })

    # Act
    first_result = humidity_service.save_humidity(first_dto)
    second_result = humidity_service.save_humidity(second_dto)

    # Assert
    assert first_result.status == ResultStatusHTTP.CREATED
    assert second_result.status == ResultStatusHTTP.CREATED

    # Kontrollerar att den andra mätningen blev den senaste
    assert humidity_service.get_latest_humidity() == second_result.measurement

    # Kontrollerar att båda mätningarna sparades
    assert len(humidity_service.get_all_humidity()) == 2

    # Kontrollerar att den senaste mätningen har rätt värde
    assert humidity_service.get_latest_humidity().value == 52.3