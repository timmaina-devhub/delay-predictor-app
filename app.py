from fastapi import FastAPI
from domain.domain import DelayRequest, DelayResponse
from service.delay_service import DelayService

delay_app=FastAPI()

@delay_app.post("/predict_delay")
async def predict_delay(request: DelayRequest)->DelayResponse:
    service = DelayService()
    response = service.predict_delay(request)
    return response