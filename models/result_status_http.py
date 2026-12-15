# importerar enum funktionaliteten. Enum används för att definiera en begränsad uppsättning tillåtna värden. 
from enum import Enum

#classen ÄRVER Enum funktionaliteten.
# användning av korrekta HTTP statuskoder.
class ResultStatusHTTP(Enum):
    OK = 200
    CREATED = 201
    INVALID = 400
    NOT_FOUND = 404
    ALREADY_EXISTS = 409
    FAILED = 500
