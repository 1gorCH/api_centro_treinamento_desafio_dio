# 🏋️‍♂️ Workout API – API para Academia de Crossfit

Este projeto é uma **API REST assíncrona** desenvolvida com **FastAPI** para gerenciar atletas, centros de treinamento e categorias em uma competição de **CrossFit**.  
Ele faz parte de um desafio da **DIO (Digital Innovation One)** e foi implementado com foco em boas práticas, paginando resultados, tratando exceções e personalizando respostas.

---

## ✅ Funcionalidades Implementadas

✔ **Adição de query parameters nos endpoints**:
- **atleta**
    - Filtrar por **nome**
    - Filtrar por **CPF**

✔ **Customização das respostas de retorno**:
- `GET /atletas` retorna:
    - Nome do atleta
    - Centro de treinamento
    - Categoria

✔ **Manipulação de exceções de integridade dos dados**:
- Quando houver duplicidade no CPF, retorna:
    - **Mensagem:**  
      `Já existe um atleta cadastrado com o CPF: x`
    - **Status code:** `303`

✔ **Paginação com `fastapi-pagination`**:
- Suporte a **limit** e **offset** para resultados paginados.

---

## 🛠 Tecnologias Utilizadas
- **Python 3.11+**
- **FastAPI**
- **SQLAlchemy**
- **Alembic** (migrações do banco)
- **PostgreSQL**
- **Uvicorn** (servidor ASGI)
- **fastapi-pagination**

---

## ⚙️ Como Rodar o Projeto Localmente

### **1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/api_centro_treinamento_desafio_dio.git
cd api_centro_treinamento_desafio_dio
```

### **2. Crie e ative o ambiente virtual**
```bash
python -m venv .venv
# Ativar no Windows:
.venv\Scripts\activate
```
### **3. Instale as dependências**
```bash
pip install -r requirements.txt
```
### **4. Configure o banco de dados**
```bash
CREATE DATABASE workout;
CREATE USER workout WITH PASSWORD 'workout';
GRANT ALL PRIVILEGES ON DATABASE workout TO workout;
```
### **Defina a URL no alembic.ini:**
```bash
sqlalchemy.url = postgresql+psycopg2://workout:workout@localhost:5432/workout
```
### **5. Rode as migrações**
```bash
alembic upgrade head
```
### **6. Inicie a API**
```bash
uvicorn main:app --reload
```
### **Acesse:**
```bash
http://127.0.0.1:8000/docs
```
