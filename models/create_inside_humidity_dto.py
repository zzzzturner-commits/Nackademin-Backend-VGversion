# Här kallar vi på biblioteket pydantic och säger att vi ska använda oss av BaseModel och Field(import)
# Används för kontroll av dtatyper och valideringsfel. [Required] delen i c# och för att kunna använda oss av required behövde vi builder.services.AddValidation(); samma princip typ, isch
# Pydantic används för att slippa skriva egna if satser. exempelvis value.
# ConfigDict används för att kravet "mätvärdet måste vara ett ändligt tal" finns. Med ConfigDict kan vi kontrollera detta då NaN, Infinity och -Infinity måste avvisas.
# Field_validator används för att kunna kontrollera att tidszoninformation finns.
from pydantic import BaseModel, ConfigDict, Field, field_validator

# datetime används för att få rätt format
from datetime import datetime  

# Literal används för att kunna kontrollera att endast dessa värden accepteras.
from typing import Literal          

# Här ÄRVER vår klass funktionalitet från pydantic (BaseModel). Validering. Fältena görs obligatoriska i pydantic
class CreateInsideHumidityDto(BaseModel): 
    # model_config regel för hela klassen, ConfigDict skapar en konfiguration med olika inställningar, allow_inf_nan=False förbjuder icke-ändliga flyttal
    model_config = ConfigDict(allow_inf_nan=False)                               
    # Här används field för pattern recognition, i detta fall \S den får inte innehålla nullorwhitespace och alias används för att pydantic ska förstå att json fältet deviceId ska kopplas till device_id. Användbart då olika system använder olika namngivningskonventioner.
    device_id: str = Field(pattern=r"\S", alias="deviceId")
    # Literal används för att endast humidity ska accepteras, measurement_type beskriver typen av värde bättre men det är aliaset type som är värdet från sensorn                           
    measurement_type: Literal["humidity"] = Field(alias="type")        
    location: str = Field(pattern=r"\S", )
    #ge = Greater than or equal, le = less than or equal. Används för att luftfuktigheten ska befinna sig mellan dessa värden. 0 och 100 totalvärden som inte får över- eller understigas. float för att det hanterar både heltal och decimaltal, inget uttryckligt krav på decimalaritmetik.
    value: float = Field(..., ge=0, le=100)
     #Literal används för att endast % ska accepteras 
    unit: Literal["%"]
    timestamp: datetime

    # field_validator som ingår i pydantic gör att timestamp kan kontrolleras.
    @field_validator("timestamp")
    #gör metoden till en klassmetod
    @classmethod
    #refererar till classmetoden, value är det värdet som ska valideras som här är datetime 
    def validate_timestamp(cls, value: datetime):
        # här kontrolleras om datetime innehåller tzinfo ,timezoneinfo. Så om tzinfo är null/none eller om utcoffset, tidszonsförskjutning, är null/none gör detta.
        if value.tzinfo is None or value.utcoffset() is None:
            #om raden ovan stämmer skicka det här
            raise ValueError("Timestamp must include timezone information")
        # är det korrekt returnera det här.
        return value