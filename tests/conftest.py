#conftest används för att skapa en gemensam testmiljö som testerna 
# kan använda utan att behöva bygga upp det inför varje nytt test.
# Separerar testernas förberedelser från själva testlogiken.

import pytest

from repositorys.inside_humidity_repository import InsideHumidityRepository
from services.inside_humidity_service import InsideHumidityService

@pytest.fixture
def humidity_service():
    # skapar en ny repository inför varje test
    repository = InsideHumidityRepository()

    # skapar en service som använder sig av det nya repositoryt
    service = InsideHumidityService(repository)

    return service
