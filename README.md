# API Flask - Carros

API REST simples desenvolvida com Flask para operações CRUD de carros.

## Tecnologias utilizadas

- Python
- Flask
- Postman

---

## Funcionalidades

- Listar carros
- Cadastrar carros
- Atualizar carros
- Deletar carros

---

## Estrutura do projeto

```bash
api_flask_carros/
│
├── main.py
├── db.py
├── requirements.txt
└── .gitignore
```

---

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/api-flask-carros.git
```

### 2. Entrar na pasta

```bash
cd api-flask-carros
```

### 3. Criar ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar ambiente virtual

#### Windows

```bash
venv\Scripts\activate
```

### 5. Instalar dependências

```bash
pip install -r requirements.txt
```

### 6. Executar a aplicação

```bash
python main.py
```

---

## Rotas da API

### GET - Listar carros

```http
GET /carros
```

---

### POST - Cadastrar carro

```http
POST /carros
```

Exemplo:

```json
{
    "id": 6,
    "marca": "Fiat",
    "modelo": "Elba",
    "ano": 1997
}
```

---

### PUT - Atualizar carro

```http
PUT /carros/1
```

---

### DELETE - Remover carro

```http
DELETE /carros/1
```

---

## Autor

Projeto desenvolvido para estudos de desenvolvimento Back-end com Flask.