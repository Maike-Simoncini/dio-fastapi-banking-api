# 🏦 API Bancária Assíncrona com FastAPI
Este projeto é uma solução moderna e eficiente para o desafio de back-end da trilha de Python da **Digital Innovation One (DIO)**. A aplicação consiste em uma API RESTful assíncrona que gerencia operações bancárias essenciais, com foco em segurança, performance e integridade de dados.
## 🚀 Tecnologias e Arquitetura
O projeto foi construído utilizando as melhores práticas de desenvolvimento Python:
 * **Python 3.10+**
 * **FastAPI**: Framework de alta performance com suporte nativo a operações assíncronas.
 * **JWT (JSON Web Tokens)**: Implementação de autenticação e autorização segura.
 * **Pydantic**: Validação rigorosa de dados e tipagem (Data Integrity).
 * **Uvicorn**: Servidor ASGI para execução do ambiente.
### Estrutura Modular do Projeto
A arquitetura foi separada por responsabilidades para facilitar a manutenção e escalabilidade:
```text
dio-fastapi-banking-api/
├── api/       # Camada de rotas e lógica de negócio (Endpoints)
├── core/      # Configurações globais e segurança (JWT)
├── schemas/   # Modelos de dados e validação (Pydantic)
├── main.py    # Ponto de entrada e inicialização da aplicação
└── requirements.txt # Gerenciamento de dependências

```
## 🛠️ Funcionalidades
 * **Autenticação JWT**: Proteção de endpoints sensíveis via tokens de acesso.
 * **Operações Bancárias**: Cadastro de depósitos e saques de forma assíncrona.
 * **Validação de Negócio**:
   * Bloqueio de saques superiores ao saldo disponível.
   * Impedimento de transações com valores negativos ou nulos.
 * **Extrato Detalhado**: Histórico completo de movimentações por conta.
 * **Documentação Automática**: Interface interativa via Swagger UI e ReDoc.
## 🔧 Como Executar o Projeto
 1. **Clone o repositório**:
   ```bash
   git clone https://github.com/Maike-Simoncini/dio-fastapi-banking-api.git
   cd dio-fastapi-banking-api
   
   ```
 2. **Instale as dependências**:
   ```bash
   pip install -r requirements.txt
   
   ```
 3. **Inicie o servidor**:
   ```bash
   uvicorn main:app --reload
   
   ```
 4. **Acesse a documentação**:
   Abra o navegador em: http://127.0.0.1:8000/docs
## 🔐 Como Testar a Autenticação
Para realizar transações, você precisa estar autenticado:
 1. No Swagger (/docs), clique no botão **Authorize**.
 2. Utilize as credenciais de teste (configuradas no main.py):
   * **Usuário**: maike_user
   * **Senha**: 123
 3. Após o login, o token será injetado automaticamente nos cabeçalhos das requisições de depósito, saque e extrato.
>
Desenvolvido por [Maike Simoncini da Silva](https://www.linkedin.com/in/maike-simoncini-da-silva-9769b2287) 🚀
