# FINANCE-CORE-API

API desenvolvida com Django e Django REST Framework para gerenciamento de ativos, investimentos e autenticação com JWT.

## Tecnologias
- Python
- Django
- Django REST Framework
- JWT Authentication
- SQLite

## Funcionalidades
- Cadastro de usuários
- Login com JWT
- CRUD de ativos
- CRUD de investimentos
- Testes de endpoints via Postman

## Como rodar o projeto
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver