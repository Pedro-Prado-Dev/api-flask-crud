from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app():
    """Factory da aplicação Flask (padrão do minicurso)."""
    app = Flask(__name__)

    # SQLite local — arquivo criado automaticamente em instance/
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///cafeteria.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    # Importa models para o SQLAlchemy conhecê-los antes do create_all
    from app import models  # noqa: F401

    # Registra a blueprint (como no slide do __init__.py do app)
    from app.produtos import bp as produtos_bp

    app.register_blueprint(produtos_bp)

    @app.get("/")
    def health():
        return {
            "mensagem": "API Flask CRUD — Fábrica de Talentos",
            "recursos": ["/produtos"],
        }

    with app.app_context():
        db.create_all()

    return app
