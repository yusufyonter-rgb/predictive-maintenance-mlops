from typing import Literal
from pydantic import BaseModel, Field


class MakineVerisi(BaseModel):
    type: Literal["L", "M", "H"]

    air_temperature: float = Field(gt=250, lt=350)
    process_temperature: float = Field(gt=250, lt=350)
    rotational_speed: int = Field(gt=0, lt=5000)
    torque: float = Field(ge=0, lt=200)
    tool_wear: int = Field(ge=0, lt=500)


class TahminSonucu(BaseModel):
    ariza_tahmini: int
    ariza_olasiligi: float
    mesaj: str
    model_versiyonu: str