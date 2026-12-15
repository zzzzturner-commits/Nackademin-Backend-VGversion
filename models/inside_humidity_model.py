# Import av datetime formatet
from datetime import datetime
# Import av dekoratorn dataclass
from dataclasses import dataclass

#dataclass används för att skriva mindre kod. Genererar bl.a kontruktor __init__ ,
#(Även __repr__ som är en läsbar representation av objektet och __eq__ som ger möjlighet att jämföra objekt utifrån deras fält) 
@dataclass
# själva klassen och dess attribut.
#utan dataclass hade jag behövt skriva(self) samt stoppa in värdena. då hade jag även behövt att börja med self. framför varje attribut
class InsideHumidityModel:
    device_id: str
    measurement_type: str
    location: str
    value: float
    unit: str
    timestamp: datetime
