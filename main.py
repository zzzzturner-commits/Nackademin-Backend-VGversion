from fastapi import FastAPI

from endpoints.inside_humidity_endpoints import router as humidity_router

#skapar fast api applikationen
app = FastAPI(
    title = "Inside humidity api",
    description = "Api for receving and retriving inside humidity measurements"
)

# registrerar endpoints för luftfuktighet
app.include_router(humidity_router)