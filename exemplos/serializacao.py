"""
Bloco 02 — Demonstração de serialização / desserialização com JSON.
Execute: python exemplos/serializacao.py
"""

import json
from pathlib import Path

pedido = {
    "cliente": "Ana Souza",
    "mesa": 7,
    "itens": [{"nome": "Café espresso", "quantidade": 2, "preco_unitario": 6.5}],
}

# Serializar: objeto Python -> texto JSON (para viajar na rede)
texto_json = json.dumps(pedido, ensure_ascii=False, indent=2)
print("=== Serializado (Python -> JSON) ===")
print(texto_json)

# Desserializar: texto JSON -> objeto Python
reconstruido = json.loads(texto_json)
print("\n=== Desserializado (JSON -> Python) ===")
print(type(reconstruido), reconstruido["cliente"], reconstruido["mesa"])

# Arquivo de exemplo do exercício da cafeteria
arquivo = Path(__file__).with_name("pedido_cafeteria.json")
with arquivo.open(encoding="utf-8") as f:
    do_arquivo = json.load(f)

total = sum(i["quantidade"] * i["preco_unitario"] for i in do_arquivo["itens"])
print(f"\nTotal do pedido de {do_arquivo['cliente']}: R$ {total:.2f}")
