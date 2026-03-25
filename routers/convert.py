from fastapi import APIRouter
from models.schemas import Speed, Cartesian, Polar
import math
from services.currency_service import convert_currency
from models.schemas import CurrencyConvertRequest

router = APIRouter(prefix="/convert", tags=["Convert"])

@router.post("/ms-to-kmh")
def ms_to_kmh(speed: Speed):
    return {"kmh": speed.value * 3.6}

@router.post("/kmh-to-ms")
def kmh_to_ms(speed: Speed):
    return {"ms": speed.value / 3.6}

@router.post("/cartesian-to-polar")
def cartesian_to_polar(data: Cartesian):
    r = math.sqrt(data.x**2 + data.y**2)
    theta = math.atan2(data.y, data.x)
    return {"r": r, "theta": theta}

@router.post("/polar-to-cartesian")
def polar_to_cartesian(data: Polar):
    x = data.r * math.cos(data.theta)
    y = data.r * math.sin(data.theta)
    return {"x": x, "y": y}

@router.post("/currency/convert")
def currency_convert(data: CurrencyConvertRequest):
    return convert_currency(
        data.from_currency,
        data.to_currency,
        data.amount
    )