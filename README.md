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
