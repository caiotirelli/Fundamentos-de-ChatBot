import json

def carregar_estoque():
    with open('estoque.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def responder(mensagem):
    estoque = carregar_estoque()
    mensagem = mensagem.lower()

    for item in estoque:
        if item["nome"] in mensagem:
            return f"Temos {item['quantidade']} unidades de {item['nome']}."

    if "estoque" in mensagem:
        lista = [f"{item['nome']} ({item['quantidade']})" for item in estoque]
        return "Itens em estoque: " + ", ".join(lista)

    if "saida" in mensagem:
        return "Para registrar saída, informe: 'saida nome_do_item quantidade'"

    if "oi" in mensagem or "ola" in mensagem:
        return "Olá! Sou o assistente do almoxarifado. Como posso ajudar?"

    return "Não entendi sua solicitação. Tente perguntar sobre um material."
