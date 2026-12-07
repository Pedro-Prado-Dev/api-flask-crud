# api-flask-crud

Projeto de apoio do minicurso **Desenvolvimento de APIs REST** (Fábrica de Talentos).

API Flask com Blueprint + SQLAlchemy (SQLite) e CRUD completo do recurso `/produtos`, alinhada aos exemplos dos slides.

## Estrutura

```
api-flask-crud/
├── app/
│   ├── __init__.py          # create_app + registro da blueprint
│   ├── models.py            # Model Produto (ORM)
│   └── produtos/
│       ├── __init__.py      # Blueprint /produtos
│       └── routes.py        # GET, POST, PUT, DELETE
├── exemplos/
│   ├── pedido_cafeteria.json
│   └── serializacao.py
├── postman/
│   └── api-flask-crud.postman_collection.json
├── app.py
├── requirements.txt
├── ROTEIRO.md               # Roteiro da aula + setup de ambiente
└── README.md
```

## Setup rápido

```powershell
cd D:\Projects\api-flask-crud
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Abra [http://127.0.0.1:5000/](http://127.0.0.1:5000/).

Detalhes, troubleshooting e sequência didática: veja **[ROTEIRO.md](ROTEIRO.md)**.

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Health / info |
| GET | `/produtos` | Lista produtos |
| GET | `/produtos/<id>` | Busca por id |
| POST | `/produtos` | Cria produto |
| PUT | `/produtos/<id>` | Atualiza produto |
| DELETE | `/produtos/<id>` | Remove produto |

### Exemplo POST

```http
POST /produtos
Content-Type: application/json

{
  "nome": "Café espresso",
  "descricao": "Café curto e intenso",
  "preco": 6.5,
  "categoria": "Bebidas",
  "estoque": 40,
  "disponivel": true
}
```

## Postman

Importe `postman/api-flask-crud.postman_collection.json` e execute Create → Get → Update → Delete.
