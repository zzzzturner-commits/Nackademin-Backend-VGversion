from datetime import datetime

from repositorys.inside_humidity_repository import InsideHumidityRepository
from models.inside_humidity_model import InsideHumidityModel

#I service testerna användes fixturen humidity_service från conftest
#Här testas repositoryt enskilt. Därför skapas ett nytt repository direkt i testet
# känt utgångsläge som är tomt.
# gör att testerna blir oderoende av servicen


def test_latest_humidity_returns_none_wehn_repository_is_empty():
    #arrange
    #skapa ett nytt repository utan sparade mätningar
    repository = InsideHumidityRepository()

    #act
    # hämta den senast mätningen
    result = repository.get_latest_humidity()


    #assert
    #kontrollera att ingen mätning finns
    assert result is None

# verifiera att repositoryt tar emot en modell, lagrar den och kan returnera den igen via get_all_humidity
def test_add_humidity_and_get_all_returns_saved_measurement():

    #arrange
    #skapa repository och en ny mätning
    repository = InsideHumidityRepository()

    humidity_model = InsideHumidityModel(
        device_id="humidity-inside-01",
        measurement_type="humidity",
        location="inside",
        value=45.5,
        unit="%",
        timestamp=datetime.fromisoformat("2026-12-21T08:15:00+01:00")
    )

    #act
    #spara mätningen och hämta alla mätningar
    repository.add_humidity(humidity_model)
    result = repository.get_all_humidity()

    #assert
    #kontrollera att mätningen finns i listan
    assert len(result) == 1
    assert result[0] == humidity_model

def test_get_all_humidity_returns_last_added_measurement():

    #arrange
    #skapa repositoryt och två mätningar

    repository = InsideHumidityRepository()

    first_humidity = InsideHumidityModel(
        device_id="humidity-inside-01",
        measurement_type="humidity",
        location="inside",
        value=45.5,
        unit="%",
        timestamp=datetime.fromisoformat("2026-12-21T08:15:00+01:00")
    )

    second_humidity = InsideHumidityModel(
        device_id="humidity-inside-02",
        measurement_type="humidity",
        location="inside",
        value=52.0,
        unit="%",
        timestamp=datetime.fromisoformat("2026-12-21T08:18:00+01:00")
    )


    #act
    # spara båda mätningarna
    repository.add_humidity(first_humidity)
    repository.add_humidity(second_humidity)

    result = repository.get_latest_humidity()

    #assert
    #kontrollera att den senast sparade mätningen returneras
    assert result == second_humidity
    assert result.value == 52.0