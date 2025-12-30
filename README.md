# FastAPI Authentication API com JWT

API REST de autenticação com foco em boas práticas de segurança com **FastAPI** e **SQLAlchemy**, implementando boas práticas de segurança com hashing de senhas e autenticação baseada em JWT.

##  O que é

Uma aplicação backend que fornece um sistema completo de autenticação e autorização. Permite que usuários criem contas, façam login e acessem recursos protegidos através de tokens JWT. Ideal para servir como base de segurança em aplicações modernas.

## Stack

- **FastAPI** - Framework web assíncrono de alta performance
- **SQLAlchemy** - ORM para manipulação de banco de dados
- **SQLite** - Banco de dados relacional leve
- **Pydantic** - Validação de dados com type hints
- **python-jose** - Implementação de JWT
- **Passlib + Bcrypt** - Hashing seguro de senhas
- **Alembic** - Versionamento de schema do banco de dados
- **Uvicorn** - Servidor ASGI

## Features

- **Criação de Conta** - Registro de novos usuários com validação de email
- **Autenticação JWT** - Geração de access tokens e refresh tokens
- **Hashing Seguro** - SHA256 + Bcrypt para senhas maiores que 72 bytes
- **Proteção de Rotas** - Middleware para validar tokens em endpoints protegidos
- **Migrations** - Alembic para versionamento do schema
- **Validação de Dados** - Schemas Pydantic com regras de negócio
- **Refresh Token** - Renovação de tokens de acesso expirados

## Como Rodar

### Pré-requisitos
- Python 3.11+
- pip

### Instalação

```bash
# Clone o repositório
git clone <seu-repo>
cd authAPI

# Crie um ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate

# Instale as dependências
pip install -r requirements.txt
```

### Configuração

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=sua-chave-super-secreta-aqui
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Executar Migrations

```bash
alembic upgrade head
```

### Iniciar o Servidor

```bash
uvicorn main:app --reload
```

A API estará disponível em `http://localhost:8000`

### Documentação Interativa

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 📝 Endpoints Principais

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `POST` | `/auth/create_account` | Criar nova conta |
| `POST` | `/auth/login` | Realizar login e receber tokens |
| `GET` | `/auth/refresh_token` | Renovar access token (requer refresh token) |
| `GET` | `/` | Health check da API |

### Exemplo de Uso

```bash
# Criar conta
curl -X POST "http://localhost:8000/auth/create_account" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "joao",
    "email": "joao@example.com",
    "password": "senha123456"
  }'

# Login
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "joao@example.com",
    "password": "senha123456"
  }'

# Usar token em rota protegida
curl -X GET "http://localhost:8000/auth/refresh_token" \
  -H "Authorization: Bearer seu_access_token_aqui"
```

## 🔒 Segurança

- Senhas são hashadas com SHA256 + Bcrypt (suporta senhas > 72 bytes)
- Tokens JWT com expiração configurável
- Validação de email com Pydantic
- Constraints de senha (mínimo 8 caracteres)
- Proteção contra SQL Injection via SQLAlchemy ORM

## 📦 Estrutura do Projeto

```
authAPI/
├── models/          # Modelos SQLAlchemy
├── routes/          # Endpoints da API
├── schema/          # Validação Pydantic
├── security/        # Hashing e JWT
├── alembic/         # Migrations
├── main.py          # Aplicação FastAPI
├── database.py      # Configuração do BD
├── dependecies.py   # Dependências FastAPI
└── requirements.txt # Dependências Python
```

## 🔄 Próximas Melhorias

- [ ] **Logout com Blacklist de Tokens** - Implementar invalidação de tokens
- [ ] **2FA (Two-Factor Authentication)** - Autenticação em dois fatores
- [ ] **Social Login** - Integração com Google/GitHub OAuth
- [ ] **Rate Limiting** - Proteção contra brute force
- [ ] **Email Verification** - Confirmação de email antes de ativar conta
- [ ] **Roles & Permissions** - Sistema de autorização baseado em papéis
- [ ] **Auditoria** - Logs de tentativas de login e alterações
- [ ] **Tests** - Cobertura completa com pytest
- [ ] **Documentação OpenAPI** - Melhorar schemas da API
- [ ] **PostgreSQL** - Migrar de SQLite para banco em produção

---

Projeto desenvolvido para fins de aprendizado e portfólio, com foco em arquitetura backend e segurança.