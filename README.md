# Inside Humidity API

## Projektbeskrivning

Detta projekt är en individuell uppgift inom QA och mjukvarutestning, utvecklad med Python och FastAPI.

Applikationen tillhandahåller ett REST API för hantering av luftfuktighetsmätningar inomhus. Den tar emot mätdata, validerar inkommande information, lagrar giltiga mätningar i minnet och gör det möjligt för klienter att hämta den senaste giltiga mätningen.

Projektet fokuserar på backendutveckling, mjukvarukvalitet, datavalidering, separation av ansvar och automatiserad testning.

## Tekniker

- Python
- FastAPI
- Pydantic
- Pytest
- REST API
- In-memory Repository

## Arkitektur

Applikationen är uppbyggd enligt en lagerindelad struktur där olika komponenter ansvarar för separata delar av systemets funktionalitet. Syftet är att skapa en lösning som är lättare att förstå, testa, underhålla och vidareutveckla.

### Systemets flöde

När en klient skickar en luftfuktighetsmätning till API:et passerar informationen genom följande komponenter:

1. **Endpoint** tar emot HTTP-anropet och hanterar kommunikationen med klienten.
2. **DTO (Data Transfer Object)** representerar inkommande data och använder Pydantic för grundläggande datavalidering.
3. **Service** ansvarar för affärslogik och ytterligare validering av mätvärden innan de lagras.
4. **Repository** ansvarar för lagring och hämtning av mätningar. I detta projekt används en lista i minnet i stället för en databas.
5. **Model** representerar en giltig luftfuktighetsmätning i applikationen.
6. **Result** används för att returnera resultatet av serviceoperationen, inklusive status och eventuell mätdata.
7. **ResultStatusHTTP** är en enum som innehåller HTTP-statuskoder som används för att representera resultatet.

### Ansvarsfördelning

Projektet följer principen om Single Responsibility Principle (SRP), vilket innebär att varje komponent har ett avgränsat ansvar.

- **DTO:** Hanterar strukturen och grundläggande validering av inkommande data.
- **Model:** Representerar mätdata i applikationen.
- **Service:** Hanterar affärsregler och validering.
- **Repository:** Hanterar lagring och hämtning av mätdata.
- **Endpoint:** Hanterar HTTP-anrop och omvandlar service-resultat till HTTP-svar.

Denna uppdelning gör det möjligt att testa de olika delarna separat och bidrar till en mer underhållbar och testbar kodbas.

### Lagring

Applikationen använder ett in-memory Repository för att lagra mätningar. Detta innebär att data lagras i programmets minne och inte i en databas eller extern fil.

Repositoryt kan lagra flera giltiga mätningar och tillhandahåller funktionalitet för att hämta samtliga mätningar eller den senast registrerade mätningen.

Eftersom lagringen sker i minnet försvinner data när applikationen avslutas eller startas om.

## Projektstruktur

Projektet är organiserat i separata mappar för att tydliggöra ansvarsfördelningen mellan applikationens olika delar.

```text
enskild-inlamning/
│
├── endpoints/
│   └── inside_humidity_endpoints.py
│
├── models/
│   ├── create_humidity_result.py
│   ├── create_inside_humidity_dto.py
│   ├── inside_humidity_model.py
│   └── result_status_http.py
│
├── repositories/
│   └── inside_humidity_repository.py
│
├── services/
│   └── inside_humidity_service.py
│
├── tests/
│   ├── conftest.py
│   ├── test_create_inside_humidity_dto.py
│   ├── test_inside_humidity_api.py
│   ├── test_inside_humidity_repository.py
│   └── test_inside_humidity_service.py
│
├── main.py
├── manual_service_check.py
├── test_dto_manual.py
├── .gitignore
└── README.md
```

### Mappbeskrivning

- **endpoints:** Hanterar API:ets HTTP-anrop.
- **models:** Innehåller DTO, Model och Result samt enum för HTTP-statuskoder.
- **repositories:** Hanterar lagring och hämtning av mätdata i minnet.
- **services:** Innehåller applikationens affärslogik och validering.
- **tests:** Innehåller automatiserade tester för applikationens olika lager.
- **main.py:** Startar FastAPI-applikationen och kopplar samman dess komponenter.
- **manual_service_check.py** Skript för manuell kontroll av service-lagrets funktionalitet.
- **test_dto_manual.py** Skript för manuell kontroll av DTO-validering.
- **.gitignore:** Anger vilka filer och mappar Git ska ignorera.

## Installation och uppstart

### Förutsättningar

För att köra projektet krävs:

- Python 3.10 eller senare
- Git
- En terminal, exempelvis terminalen i Visual Studio Code

### 1. Klona projektet

Klona repositoryt från GitHub och gå till projektmappen:

```bash
git clone https://github.com/zzzzturner-commits/Nackademin-Backend-VGversion.git
cd Nackademin-Backend-VGversion
```

### 2. Skapa en virtuell miljö

Skapa en virtuell Python-miljö:

```bash
python -m venv .venv
```

Aktivera miljön i Windows:

```bash
.venv\Scripts\activate
```

### 3. Installera beroenden

Projektets beroenden finns samlade i filen `requirements.txt`.

Installera samtliga beroenden med följande kommando:

```bash
pip install -r requirements.txt
```

### 4. Starta applikationen

Starta FastAPI-applikationen med Uvicorn:

```bash
uvicorn main:app --reload
```

API:et startas då lokalt och kan nås via:

```text
http://127.0.0.1:8000
```

FastAPI tillhandahåller även interaktiv API-dokumentation via Swagger UI:

```text
http://127.0.0.1:8000/docs
```

### 5. Köra automatiserade tester

För att köra projektets automatiserade tester används pytest:

```bash
pytest
```

Vid den senaste fullständiga testkörningen passerade samtliga 59 testfall. Resultatet visar att de automatiserade testerna godkändes vid denna körning.

## API-endpoints och användning

Applikationen tillhandahåller två endpoints för hantering av luftfuktighetsmätningar inomhus.

### POST /humidity

Endpointen tar emot en ny luftfuktighetsmätning. Inkommande data valideras innan den lagras i Repository.

**Exempel på JSON-anrop:**

```json
{
  "deviceId": "humidity-inside-01",
  "type": "humidity",
  "location": "inside",
  "value": 45.6,
  "unit": "%",
  "timestamp": "2026-12-23T10:30:00+01:00"
}
```

**Förväntade svar:**

| HTTP-statuskod | Beskrivning |
|---|---|
| 201 Created | Mätningen har validerats och lagrats. |
| 400 Bad Request | Mätningen avvisas av Service på grund av ogiltiga värden. |
| 422 Unprocessable Entity | Inkommande data uppfyller inte DTO:ns valideringsregler. |

### GET /humidity/latest

Endpointen hämtar den senast lagrade giltiga luftfuktighetsmätningen från Repository.

**Förväntade svar:**

| HTTP-statuskod | Beskrivning |
|---|---|
| 200 OK | Den senaste giltiga mätningen returneras. |
| 404 Not Found | Ingen luftfuktighetsmätning finns lagrad. |

**Exempel på svar vid lyckad hämtning:**

```json
{
  "device_id": "humidity-inside-01",
  "measurement_type": "humidity",
  "location": "inside",
  "value": 45.6,
  "unit": "%",
  "timestamp": "2026-12-23T10:30:00+01:00"
}
```

### Datavalidering

API:et kontrollerar att inkommande mätdata uppfyller projektets krav.

- `deviceId` måste innehålla ett värde och får inte bestå enbart av blanksteg.
- `type` ska vara `humidity`.
- `location` ska vara `inside`.
- `value` ska vara ett numeriskt värde mellan 0 och 100 inklusive gränsvärdena.
- `unit` ska vara `%`.
- `timestamp` ska innehålla ett giltigt datum och klockslag med tidszon.

Ogiltiga mätningar lagras inte och ersätter inte den senast lagrade giltiga mätningen.

## Testning och teststrategi

Projektet använder pytest för automatiserad testning av applikationens olika lager. Testerna verifierar både enskilda komponenters funktionalitet och API:ets beteende vid giltiga och ogiltiga anrop.

### Automatiserade tester

Testloggen för automatiserade tester innehåller 49 dokumenterade testfunktioner. Pytest rapporterar 59 passerade testfall eftersom vissa testfunktioner är parametriserade och körs flera gånger med olika testdata. Varje parametrerad körning räknas som ett separat testfall i pytest-resultatet, men dokumenteras under samma testfunktion i testloggen.

Testerna är uppdelade i separata testfiler för att tydliggöra vilken komponent som verifieras.

| Testfil | Testområde |
|---|---|
| `test_create_inside_humidity_dto.py` | DTO-validering av inkommande mätdata, datatyper, obligatoriska fält och tillåtna värden. |
| `test_inside_humidity_service.py` | Service-lagrets affärslogik, validering och hantering av giltiga och ogiltiga mätningar. |
| `test_inside_humidity_repository.py` | Repositoryts lagring och hämtning av mätningar. |
| `test_inside_humidity_api.py` | API:ets endpoints, HTTP-statuskoder, svar och hantering av felaktiga anrop. |

Testerna omfattar bland annat:

- Giltiga och ogiltiga luftfuktighetsvärden.
- Gränsvärdena 0 och 100 procent.
- Saknade eller felaktiga fält.
- Ogiltiga tidsstämplar och tidszoner.
- Felaktiga mätningstyper och enheter.
- Hämtning av den senaste giltiga mätningen.
- Att ogiltiga mätningar inte ersätter tidigare giltiga mätningar.
- API:ets svar vid tom lagring.

### Testresultat

Vid den senaste fullständiga testkörningen passerade samtliga 59 testfall.

Testerna körs med följande kommando:

```bash
python -m pytest -v
```

### Manuella kontrollskript

Projektet innehåller även två manuella kontrollskript:

- `test_dto_manual.py` – verifierar manuellt skapande av DTO och överföring av mätdata till Model.
- `manual_service_check.py` – verifierar manuellt Service-lagrets hantering av giltiga och ogiltiga mätningar samt att ogiltiga mätningar inte ersätter tidigare giltiga data.

### Testdokumentation

Testresultat och spårbarhet mellan krav och testfall dokumenteras i en separat Excel-fil.

Dokumentationen innehåller krav- och testmatris, manuell testlogg, automatiserad testlogg och testöversikt.

Syftet är att tydliggöra vilka krav som verifieras, hur de testas och vilket resultat testningen ger.

## Begränsningar och vidareutveckling

Applikationen är utvecklad för att hantera luftfuktighetsmätningar inomhus och är avgränsad till detta mätområde.

Lagringen sker i minnet via ett in-memory Repository. Det innebär att registrerade mätningar inte finns kvar efter att applikationen avslutats eller startats om. Projektet innehåller inte heller någon databas, permanent lagring eller dashboard.

Möjliga vidareutvecklingar är exempelvis:
- Införa en databas för permanent lagring av mätdata.
- Utöka API:et med fler mätområden.
- Implementera funktionalitet för att hämta historiska mätningar.
- Utveckla en dashboard för visualisering av mätdata.
