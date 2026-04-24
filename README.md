# Sistema de Gestão de Empresa (Django)

## 📌 Sobre o projeto
Este projeto é uma aplicação web desenvolvida com Django com o objetivo de simular um sistema básico de gestão empresarial.

A aplicação permite o gerenciamento de funcionários e seus dependentes, aplicando conceitos fundamentais de desenvolvimento backend.

---

## 🧠 Tecnologias utilizadas
- Python
- Django
- SQLite
- HTML (Templates do Django)
- CSS (Template Boostrasp)
- Javascript (Template Boostrasp)

---
## ⚙️ Funcionalidades

- CRUD de funcionários, dependentes, departamentos e projetos  
- Relacionamentos:
  - Dependentes vinculados a funcionários  
  - Funcionários vinculados a departamentos  
  - Projetos vinculados a departamentos  
  - Hierarquia entre funcionários (supervisor ↔ subordinado)  
- Interface administrativa via Django Admin  
- Validação de formulários

---

## 📦 Instalação

1. Clone o repositório:

```bash
git clone https://github.com/Dom-Ruan/gestao-empresa-django.git
cd gestao-empresa-django

Instale as dependências:
pip install -r requirements.txt
🚀 Execução do projeto

Execute as migrações:

python manage.py migrate

Inicie o servidor:

python manage.py runserver

Acesse no navegador:

Aplicação: http://127.0.0.1:8000/

🔐 Acesso ao painel administrativo

Para acessar o painel admin, crie um superusuário com o comando:

python manage.py createsuperuser

Depois acesse:

http://127.0.0.1:8000/admin/
