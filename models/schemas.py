from pydantic import BaseModel, Field

class HypotenuseRequest(BaseModel):
    a: float = Field(gt=0)
    b: float = Field(gt=0)

class Speed(BaseModel):
    value: float = Field(gt=0)

class Cartesian(BaseModel):
    x: float
    y: float

class Polar(BaseModel):
    r: float = Field(gt=0)
    theta: float

class CurrencyConvertRequest(BaseModel):
    from_currency: str = Field(..., example="USD")
    to_currency: str = Field(..., example="EUR")
    amount: float = Field(gt=0, example=100)