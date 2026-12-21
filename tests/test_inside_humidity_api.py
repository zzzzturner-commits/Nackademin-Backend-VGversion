import pytest

# testar APIets HTTP-anrop
def test_get_latest_humidity_returns_404_when_empty(api_client):

    #act
    response = api_client.get("/humidity/latest")

    #assert
    assert response.status_code == 404

    #kontrollerar att apiet ger ett begripligt felmeddelande
    assert response.json() == {"detail" : "No humidity measurement found"}

# Giltig POST mätning skapas, kan sparas och hämtas via GET
def test_valid_humidity_is_saved_and_can_be_retrieved(api_client):

    #arrange
    #skapar testdata för giltigt anrop
    valid_humidity = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    #act
    # sskickar Post-anropet till apiet 
    post_response = api_client.post("/humidity", json = valid_humidity)


    #assert
    # kontrollerar att apiet svarar med 201 och att rätt mätning retruneras
    assert post_response.status_code == 201
    assert post_response.json()["device_id"] == "humidity-inside-01"
    assert post_response.json()["value"] == 45.5

    assert post_response.json()["measurement_type"] == "humidity"
    assert post_response.json()["location"] == "inside"
    assert post_response.json()["unit"] == "%"
    assert post_response.json()["timestamp"] == "2026-12-21T08:15:00+01:00"

    #act 
    # Hämtar senaste mätningen med GET
    get_response = api_client.get("/humidity/latest")

    #assert 
    #kontrollerar statuskod och mätning
    assert get_response.status_code == 200
    assert get_response.json()["device_id"] == "humidity-inside-01"
    assert get_response.json()["value"] == 45.5

#Obligatoriskt fält saknas
def test_post_humidity_without_device_id_returns_422(api_client):

    #arrange
    invalid_humidity = {
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }    

    #act
    response = api_client.post("/humidity", json = invalid_humidity)

    #assert
    # Fast api använder normalt 422 som status kod när json inte uppfyller dtons pydantic validering
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "deviceId"]

# test gällande samtliga required fält.
# parametisering används för att slippa skriva 5 i princip likadana test
@pytest.mark.parametrize(
    "missing_field",
    ["type", "location", "value", "unit", "timestamp"]
)
def test_post_humidity_without_required_field_returns_422(
    api_client, missing_field
):
    # Arrange
    valid_humidity = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Tar bort det fält som testet ska kontrollera
    valid_humidity.pop(missing_field)

    # Act
    response = api_client.post("/humidity", json=valid_humidity)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", missing_field]

#Test för att kolla  så att tom sträng, tre blanksteg och tab tecken avisas pattern=r"\S"
@pytest.mark.parametrize(
    "device_id",
    ["", "   ", "\t"]
)
def test_post_humidity_with_blank_device_id_returns_422(
    api_client, device_id
):
    # Arrange
    valid_humidity = {
        "deviceId": device_id,
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act
    response = api_client.post("/humidity", json=valid_humidity)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "deviceId"]

#test för att se att value som inte är mellan 0-100 avisas.
@pytest.mark.parametrize(
    "invalid_value",
    [-1, 101]
)
def test_post_humidity_with_out_of_range_value_returns_422(
    api_client, invalid_value
):
    # Arrange
    invalid_humidity = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": invalid_value,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act
    response = api_client.post("/humidity", json=invalid_humidity)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "value"]

# test för att se så att "C", "°C", "percent" inte gå igenom kontrollen. unit ska vara %
@pytest.mark.parametrize(
    "invalid_unit",
    ["C", "°C", "percent"]
)
def test_post_humidity_with_invalid_unit_returns_422(
    api_client, invalid_unit
):
    # Arrange
    invalid_humidity = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": invalid_unit,
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act
    response = api_client.post("/humidity", json=invalid_humidity)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "unit"]

#test för att se så att timestamp utan tidszon avvisas
def test_post_humidity_without_timezone_returns_422(api_client):
    # Arrange
    invalid_humidity = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00"
    }

    # Act
    response = api_client.post("/humidity", json=invalid_humidity)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "timestamp"]

# test för att se så att felaktig formaterad timestamp avvisas.
def test_post_humidity_with_invalid_timestamp_returns_422(api_client):
    # Arrange
    invalid_humidity = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "not-a-valid-timestamp"
    }

    # Act
    response = api_client.post("/humidity", json=invalid_humidity)

    # Assert
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "timestamp"]

#test för att se att value mellan 0-100 godkänns
@pytest.mark.parametrize("value", [0, 100])
def test_post_humidity_accepts_boundary_values(api_client, value):
    # Arrange
    valid_humidity = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": value,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    # Act
    response = api_client.post("/humidity", json=valid_humidity)

    # Assert
    assert response.status_code == 201
    assert response.json()["value"] == value

#test för att se så att en ogiltig mätning inte ersätter den senaste giltiga mätningen
def test_invalid_humidity_does_not_replace_latest_valid_measurement(api_client):
    # Arrange
    valid_humidity = {
        "deviceId": "humidity-inside-01",
        "type": "humidity",
        "location": "inside",
        "value": 45.5,
        "unit": "%",
        "timestamp": "2026-12-21T08:15:00+01:00"
    }

    invalid_humidity = {
        "deviceId": "humidity-inside-02",
        "type": "humidity",
        "location": "inside",
        "value": 120,
        "unit": "%",
        "timestamp": "2026-12-21T08:20:00+01:00"
    }

    # Act
    api_client.post("/humidity", json=valid_humidity)
    invalid_response = api_client.post("/humidity", json=invalid_humidity)
    latest_response = api_client.get("/humidity/latest")

    # Assert
    assert invalid_response.status_code == 422
    assert latest_response.status_code == 200
    assert latest_response.json()["device_id"] == "humidity-inside-01"
    assert latest_response.json()["value"] == 45.5
