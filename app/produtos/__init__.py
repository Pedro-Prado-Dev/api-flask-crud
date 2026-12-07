from flask import Blueprint

# Blueprint modular — organiza as rotas do recurso /produtos
bp = Blueprint("produtos", __name__, url_prefix="/produtos")

from app.produtos import routes  # noqa: E402, F401
