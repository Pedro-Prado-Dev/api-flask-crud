from app import db


class Produto(db.Model):
    """
    Model ORM do cardápio da cafeteria.
    Critério do projeto final: pelo menos 5 atributos (+ id).
    """

    __tablename__ = "produtos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.String(255), nullable=False)
    preco = db.Column(db.Float, nullable=False)
    categoria = db.Column(db.String(80), nullable=False)
    estoque = db.Column(db.Integer, nullable=False, default=0)
    disponivel = db.Column(db.Boolean, nullable=False, default=True)

    def to_dict(self):
        """Serialização: objeto Python -> dict (depois vira JSON via jsonify)."""
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "preco": self.preco,
            "categoria": self.categoria,
            "estoque": self.estoque,
            "disponivel": self.disponivel,
        }
