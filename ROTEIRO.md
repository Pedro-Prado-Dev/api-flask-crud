# Roteiro — Desenvolvimento de APIs REST

**Programa:** Fábrica de Talentos  
**Instrutor:** Prof. Pedro Prado  
**Carga horária sugerida:** 8h (4 blocos de ~2h)  
**Projeto de apoio:** `api-flask-crud`

Este roteiro acompanha os slides e usa o código deste repositório como referência ao vivo.

---

## 0. Configuração do ambiente (fazer antes ou no início do Bloco 03)

### 0.1 Pré-requisitos

| Ferramenta | Versão sugerida | Para quê |
|---|---|---|
| Python | 3.10+ | Backend e exemplos JSON |
| pip / venv | vem com o Python | Dependências isoladas |
| VS Code ou Cursor | atual | Editar e depurar |
| Postman | desktop ou web | Testar a API (Bloco 04) |
| Git (opcional) | atual | Versionar o projeto final |

Verifique no terminal:

```powershell
python --version
pip --version
```

### 0.2 Clonar / abrir o projeto de exemplos

```powershell
cd D:\Projects\api-flask-crud
```

### 0.3 Criar e ativar o ambiente virtual

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Se a execução de scripts estiver bloqueada:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**Windows (CMD):**

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

O prompt deve mostrar `(venv)`.

### 0.4 Instalar dependências

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Pacotes usados na aula:

- `Flask` — servidor web e rotas
- `Flask-SQLAlchemy` — ORM / persistência SQLite

### 0.5 Subir a API

```powershell
python app.py
```

Acesse: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

Resposta esperada (exemplo):

```json
{
  "mensagem": "API Flask CRUD — Fábrica de Talentos",
  "recursos": ["/produtos"]
}
```

Para parar o servidor: `Ctrl + C`.

### 0.6 Checklist rápido do aluno

- [ ] Python instalado e no PATH
- [ ] `venv` criado e ativado
- [ ] `pip install -r requirements.txt` ok
- [ ] `python app.py` sobe sem erro
- [ ] Postman instalado (para o Bloco 04)

### 0.7 Problemas comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| `python` não reconhecido | Python fora do PATH | Reinstalar marcando “Add to PATH” ou usar `py` |
| Erro ao ativar venv no PowerShell | ExecutionPolicy | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| Porta 5000 em uso | Outro processo | Feche o outro terminal ou altere a porta em `app.py` |
| Módulo não encontrado | venv desativado / deps faltando | Ative o venv e rode `pip install -r requirements.txt` |

---

## Bloco 01 — Web & HTTP (~2h)

**Objetivo:** entender o contrato entre sistemas e a anatomia de uma requisição.

### Conteúdo

1. O que é uma API (analogia garçom / cozinha)
2. API vs Web Service
3. REST e critérios RESTful (cliente/servidor, stateless, cacheável)
4. REST vs SOAP (por que REST em apps modernos)
5. Anatomia HTTP: endpoint, método, headers, body
6. Verbos e CRUD: GET, POST, PUT, DELETE
7. Status: 200, 201, 400, 404 (+ curiosidade 418)

### Dinâmica sugerida

| Tempo | Atividade |
|---|---|
| 20 min | Conceito de API + analogia |
| 25 min | REST / RESTful / stateless |
| 20 min | REST vs SOAP + perguntas |
| 30 min | Anatomia HTTP + verbos + status |
| 25 min | Perguntas de fixação (slides) |

### Perguntas-chave (com resposta esperada)

1. **O que significa uma API ser “stateless”?**  
   O servidor não guarda estado das requisições anteriores; cada chamada é independente.

2. **Todo Web Service é uma API?**  
   Sim. Nem toda API é um Web Service (API é conceito mais amplo).

3. **Onde enviamos token e tipo JSON?**  
   Nos **HTTP Headers** (ex.: `Authorization`, `Content-Type: application/json`).

4. **Qual verbo só consulta dados?**  
   **GET**.

5. **POST com sucesso — qual status?**  
   **201 Created**.

### Material de apoio neste repo

- Comentários em `app/produtos/routes.py` ligando verbo ↔ ação CRUD
- Endpoint `/` para mostrar resposta JSON simples

---

## Bloco 02 — Python & JSON (~2h)

**Objetivo:** modelar dados em JSON e entender serialização.

### Conteúdo

1. Formato JSON (legível por humanos e máquinas)
2. Exercício prático: pedido de cafeteria (cliente, mesa, itens)
3. Serialização e desserialização
4. No Flask: `jsonify` (Python → JSON) e `request.get_json()` / `request.json` (JSON → Python)

### Dinâmica sugerida

| Tempo | Atividade |
|---|---|
| 15 min | Revisão rápida de estruturas (dict / list) |
| 40 min | Exercício no [jsoneditoronline.org](https://jsoneditoronline.org/) |
| 30 min | Rodar `exemplos/serializacao.py` e discutir |
| 20 min | Abrir `exemplos/pedido_cafeteria.json` e validar campos |
| 15 min | Ligar o conceito ao que a API fará no Bloco 03 |

### Exercício guiado

Modelar um pedido de cafeteria com:

- `cliente` (string)
- `mesa` (número)
- `itens` (lista de objetos com nome, quantidade, preço)
- campos extras livres (`observacao`, `status`, …)

Arquivo de referência: `exemplos/pedido_cafeteria.json`

```powershell
python exemplos/serializacao.py
```

---

## Bloco 03 — Flask & Banco (~2h)

**Objetivo:** criar API REST com Flask, Blueprint e SQLite via SQLAlchemy.

### Conteúdo

1. Configurar projeto Flask **sem** `static/` e `templates/` (foco em API)
2. App factory (`create_app`) e registro de Blueprint
3. Model ORM (`Produto`) com 5+ atributos
4. Rotas CRUD em `routes.py`
5. Persistência SQLite (`instance/cafeteria.db`)

### Mapa do código ↔ slides

| Slide / tema | Arquivo |
|---|---|
| Package da blueprint | `app/produtos/__init__.py` |
| Rotas da blueprint | `app/produtos/routes.py` |
| Registrar blueprint | `app/__init__.py` |
| Models / ORM | `app/models.py` |
| Subir o servidor | `app.py` |

### Demo ao vivo (ordem sugerida)

1. Mostrar estrutura de pastas
2. Explicar `Produto` e `to_dict()` (serialização)
3. Subir `python app.py`
4. Criar produto (POST) — status **201**
5. Listar (GET) — status **200**
6. Atualizar (PUT)
7. Remover (DELETE)
8. Buscar id inexistente — **404**
9. POST sem campos — **400**

### Body de exemplo (POST)

```json
{
  "nome": "Café espresso",
  "descricao": "Café curto e intenso",
  "preco": 6.5,
  "categoria": "Bebidas",
  "estoque": 40,
  "disponivel": true
}
```

### Endpoints

| Método | URL | Ação |
|---|---|---|
| GET | `/produtos` | Listar |
| GET | `/produtos/<id>` | Buscar um |
| POST | `/produtos` | Criar |
| PUT | `/produtos/<id>` | Atualizar |
| DELETE | `/produtos/<id>` | Remover |

---

## Bloco 04 — Testes & Projeto (~2h)

**Objetivo:** validar a API no Postman e iniciar o projeto avaliativo.

### Conteúdo

1. O que é o Postman
2. Create / Get / Update / Delete (telas do material)
3. Importar a coleção pronta deste repo
4. Enunciado do projeto final + critérios

### Passo a passo Postman

1. Abra o Postman
2. **Import** → selecione `postman/api-flask-crud.postman_collection.json`
3. Garanta que a API está rodando (`python app.py`)
4. Execute na ordem: **POST → GET → PUT → DELETE**
5. Observe status codes e o body de resposta

Variável da coleção: `baseUrl = http://127.0.0.1:5000`

### Projeto final (avaliação)

Com base no tema recebido na Fábrica de Talentos, o aluno deve entregar:

1. **1 model** com pelo menos **5 atributos**
2. **4 rotas:** GET, POST, PUT e DELETE
3. **1 request no Postman** para cada rota

**Critérios:**

- Organização do código (Blueprint / pastas)
- Uso correto do que foi aprendido
- Coerência com o tema

Este repositório (`Produto` da cafeteria) serve de **modelo de referência**, não como entrega do aluno.

### Encerramento

- Revisar dúvidas
- Indicar contatos do instrutor (slide final)
- Combinar prazo / forma de entrega do projeto

---

## Cronograma resumo

| Bloco | Tema | Entrega parcial sugerida |
|---|---|---|
| 01 | Web & HTTP | Quiz oral / slides de perguntas |
| 02 | Python & JSON | Arquivo JSON do pedido da cafeteria |
| 03 | Flask & Banco | API CRUD rodando localmente |
| 04 | Testes & Projeto | Collection Postman + início do tema final |

---

## Referência rápida de comandos

```powershell
cd D:\Projects\api-flask-crud
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python exemplos/serializacao.py
python app.py
```
