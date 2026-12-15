from dataclasses import dataclass
from models.inside_humidity_model import InsideHumidityModel
from models.result_status_http import ResultStatusHTTP

# because humans are lazy.
@dataclass
class CreateHumidityResult:
    status: ResultStatusHTTP
    # Precis som i c# varianten så ska measurement kunna returnera objektet eller null, python = None,
    # None skrivs två ggr då det anger att standardvärdet är None
    measurement: InsideHumidityModel | None = None