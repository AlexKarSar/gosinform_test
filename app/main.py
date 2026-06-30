import logging

from fastapi import FastAPI, Request

from app.controllers.people_controller import router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("registry_service")

app = FastAPI(title="Сервис взаимодействия с Реестром населения")


@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info("%s %s", request.method, request.url)
    response = await call_next(request)
    return response


app.include_router(router)
