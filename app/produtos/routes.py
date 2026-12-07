from flask import jsonify, request

from app import db
from app.models import Produto
from app.produtos import bp


@bp.get("")
@bp.get("/")
def listar_produtos():
    """GET — recupera todos os produtos (leitura, sem alterar o banco)."""
    produtos = Produto.query.all()
    return jsonify([p.to_dict() for p in produtos]), 200


@bp.get("/<int:produto_id>")
def obter_produto(produto_id):
    """GET — recupera um produto pelo id."""
    produto = Produto.query.get(produto_id)
    if produto is None:
        return jsonify({"erro": "Produto não encontrado"}), 404
    return jsonify(produto.to_dict()), 200


@bp.post("")
@bp.post("/")
def criar_produto():
    """POST — cria um novo recurso a partir do JSON do body."""
    dados = request.get_json(silent=True) or {}

    obrigatorios = ["nome", "descricao", "preco", "categoria"]
    faltando = [campo for campo in obrigatorios if campo not in dados]
    if faltando:
        return jsonify({"erro": "Campos obrigatórios ausentes", "campos": faltando}), 400

    try:
        preco = float(dados["preco"])
        estoque = int(dados.get("estoque", 0))
    except (TypeError, ValueError):
        return jsonify({"erro": "preco deve ser número e estoque deve ser inteiro"}), 400

    produto = Produto(
        nome=dados["nome"],
        descricao=dados["descricao"],
        preco=preco,
        categoria=dados["categoria"],
        estoque=estoque,
        disponivel=bool(dados.get("disponivel", True)),
    )
    db.session.add(produto)
    db.session.commit()

    # 201 Created — novo recurso criado com sucesso
    return jsonify(produto.to_dict()), 201


@bp.put("/<int:produto_id>")
def atualizar_produto(produto_id):
    """PUT — atualiza um recurso existente."""
    produto = Produto.query.get(produto_id)
    if produto is None:
        return jsonify({"erro": "Produto não encontrado"}), 404

    dados = request.get_json(silent=True) or {}
    if not dados:
        return jsonify({"erro": "Body JSON vazio ou inválido"}), 400

    if "nome" in dados:
        produto.nome = dados["nome"]
    if "descricao" in dados:
        produto.descricao = dados["descricao"]
    if "preco" in dados:
        try:
            produto.preco = float(dados["preco"])
        except (TypeError, ValueError):
            return jsonify({"erro": "preco deve ser número"}), 400
    if "categoria" in dados:
        produto.categoria = dados["categoria"]
    if "estoque" in dados:
        try:
            produto.estoque = int(dados["estoque"])
        except (TypeError, ValueError):
            return jsonify({"erro": "estoque deve ser inteiro"}), 400
    if "disponivel" in dados:
        produto.disponivel = bool(dados["disponivel"])

    db.session.commit()
    return jsonify(produto.to_dict()), 200


@bp.delete("/<int:produto_id>")
def remover_produto(produto_id):
    """DELETE — remove um recurso do servidor."""
    produto = Produto.query.get(produto_id)
    if produto is None:
        return jsonify({"erro": "Produto não encontrado"}), 404

    db.session.delete(produto)
    db.session.commit()
    return jsonify({"mensagem": "Produto removido com sucesso", "id": produto_id}), 200
