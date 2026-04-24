from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from api.endpoints import router as bank_router
from core.security import create_access_token

# Inicialização da API
app = FastAPI(
    title="DIO Bank - API Assíncrona",
    description="Sistema bancário moderno com validação de saldo e segurança JWT.",
    version="1.0.0"
)

# --- Banco de Dados Simulado ---
# No futuro, você pode substituir isso por uma conexão com Banco de Dados real
db_users = {
    "maike_user": {"password": "123"} # Simulação simples de usuário
}

# --- Rota de Autenticação (Login) ---
@app.post("/token", tags=["Autenticação"])
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Endpoint para autenticação. 
    Recebe username e password e retorna o token de acesso.
    """
    user = db_users.get(form_data.username)
    
    if not user or form_data.password != user["password"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Gera o token incluindo o nome do usuário no campo 'sub'
    access_token = create_access_token(data={"sub": form_data.username})
    
    return {"access_token": access_token, "token_type": "bearer"}

# --- Inclusão das Rotas de Operações Bancárias ---
app.include_router(
    bank_router, 
    prefix="/transacoes", 
    tags=["Operações Bancárias"]
)

# --- Rota Raiz ---
@app.get("/", tags=["Geral"])
async def root():
    return {"message": "Bem-vindo à API do DIO Bank! Acesse /docs para a documentação."}
