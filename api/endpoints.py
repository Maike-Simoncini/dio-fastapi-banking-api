from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
# Importamos os schemas e a segurança que estarão em outros arquivos
from schemas.transacao import Transacao, Extrato
from core.security import get_current_user

router = APIRouter()

# Banco de dados simulado (Em um projeto real, aqui viria a lógica do banco)
db_contas = {
    "maike_user": {"saldo": 1000.0, "transacoes": []}
}

@router.post("/deposito", status_code=status.HTTP_201_CREATED)
async def depositar(
    dados: Transacao, 
    user: str = Depends(get_current_user)
):
    """
    Realiza um depósito na conta do usuário autenticado.
    O valor deve ser maior que zero.
    """
    db_contas[user]["saldo"] += dados.valor
    db_contas[user]["transacoes"].append(dados)
    
    return {
        "mensagem": "Depósito confirmado",
        "novo_saldo": db_contas[user]["saldo"]
    }

@router.post("/saque")
async def sacar(
    dados: Transacao, 
    user: str = Depends(get_current_user)
):
    """
    Realiza um saque validando se há saldo suficiente.
    """
    saldo_atual = db_contas[user]["saldo"]
    
    if dados.valor > saldo_atual:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Saldo insuficiente para esta operação."
        )
    
    db_contas[user]["saldo"] -= dados.valor
    db_contas[user]["transacoes"].append(dados)
    
    return {
        "mensagem": "Saque realizado com sucesso",
        "novo_saldo": db_contas[user]["saldo"]
    }

@router.get("/extrato", response_model=Extrato)
async def consultar_extrato(user: str = Depends(get_current_user)):
    """
    Retorna o saldo atual e todas as movimentações da conta.
    """
    return {
        "saldo_atual": db_contas[user]["saldo"],
        "historico": db_contas[user]["transacoes"]
    }
