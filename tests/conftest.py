#conftest används för att skapa en gemensam testmiljö som testerna 
# kan använda utan att behöva bygga upp det inför varje nytt test.
# Separerar testernas förberedelser från själva testlogiken.

import pytest
from fastapi.testclient import TestClient

from main import app
from repositorys.inside_humidity_repository import InsideHumidityRepository
from services.inside_humidity_service import InsideHumidityService
from endpoints.inside_humidity_endpoints import get_humidity_service

@pytest.fixture
def humidity_service():
    # skapar en ny repository inför varje test
    repository = InsideHumidityRepository()

    # skapar en service som använder sig av det nya repositoryt
    service = InsideHumidityService(repository)

    return service

@pytest.fixture
def api_client():

    #skapar ett nytt repository för API testet
    repository = InsideHumidityRepository()

    #skapar en ny service som använder det nya repositoryt
    service = InsideHumidityService(repository)

    #ersätter endpointens vanliga service med testets service
    app.dependency_overrides[get_humidity_service] = lambda : service

    #skapar en testklient som kan skicka HTTP-anrop till APIet
    client = TestClient(app)
    
    #testet får använda clienten
    yield client

    #återställer dependency overrides efter testet. likt cancellation tokens?
    app.dependency_overrides.clear()