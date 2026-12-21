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