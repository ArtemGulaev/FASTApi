from fastapi import APIRouter, HTTPException
from models.schemas import HypotenuseRequest
import math

router = APIRouter(prefix="/math", tags=["Math"])

@router.post("/hypotenuse")
def hypotenuse(data: HypotenuseRequest):
    try:
        c = math.sqrt(data.a ** 2 + data.b ** 2)
        return {"hypotenuse": c}
    except Exception:
        raise HTTPException(status_code=400, detail="Ошибка вычисления")