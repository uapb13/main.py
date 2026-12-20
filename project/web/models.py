from pydantic import BaseModel
from typing import List

class FieldSchema(BaseModel):
    matrix: List[List[int]]

class GameResponseSchema(BaseModel):
    uuid: str
    field: FieldSchema