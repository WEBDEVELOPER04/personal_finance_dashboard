from pydantic import BaseModel
from datetime import date

class TransactionBase(BaseModel):
    date: date
    description: str
    category: str | None = None
    amount: float
    account: str | None = None

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: int

    class Config:
        orm_mode = True