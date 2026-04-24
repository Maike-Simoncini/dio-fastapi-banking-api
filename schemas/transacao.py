from pydantic import BaseModel, Field
from datetime import datetime
from typing import List

class Transacao(BaseModel):
    """
    Representa uma transação bancária (Depósito ou Saque).
    """
    tipo: str = Field(..., description="Tipo da operação: 'deposito' ou 'saque'")
    valor: float = Field(..., gt=0, description="O valor deve ser obrigatoriamente maior que zero")
    data: datetime = Field(default_factory=datetime.now)

    class Config:
        json_schema_extra = {
            "example": {
                "tipo": "deposito",
                "valor": 150.50,
                "data": "2024-04-24T10:00:00"
            }
        }

class Extrato(BaseModel):
    """
    Modelo de resposta para exibição do extrato consolidado.
    """
    saldo_atual: float
    historico: List[Transacao]

    class Config:
        json_schema_extra = {
            "example": {
                "saldo_atual": 1250.75,
                "historico": [
                    {"tipo": "deposito", "valor": 1500.00, "data": "2024-04-20T09:00:00"},
                    {"tipo": "saque", "valor": 249.25, "data": "2024-04-21T15:30:00"}
                ]
            }
        }
