from models.inside_humidity_model import InsideHumidityModel

class InsideHumidityRepository():
    def __init__(self):
        # Lagrar alla godkända luftfuktighetsmätningar i en lista
        self._humidity: list[InsideHumidityModel] = []

    def add_humidity(self, humidity_model: InsideHumidityModel) -> None:
        # Lägger till objektet humidity_model i listan _humidity. humidity_model är detsamma som InsideHumidityModel 
        self._humidity.append(humidity_model)

    def get_all_humidity(self) -> list[InsideHumidityModel]:
        # retrunerar en kopia av listan _humidity. säkerhet
        return self._humidity.copy()

    def get_latest_humidity(self) -> InsideHumidityModel | None:
        # om listan är tom finns ingen senaste mätning att returnera
        if not self._humidity:
            return None

        # Returnerar det senast tillagda objektet
        return self._humidity[-1]