# exercicio 18 dos slides aula 02 funções

def calcular_conta_churrascaria(dia, **kwargs):
    valor_base = kwargs.get('valor', 0)
    taxa_percentual = kwargs.get('taxa', 0)
    couvert = kwargs.get('couvert', 0)

    if dia == "terça-feira":
        valor_descontado = valor_base * 0.90
    elif dia == "quarta-feira":
        valor_descontado = valor_base * 0.85
    elif dia == "quinta-feira":
        valor_descontado = valor_base * 0.80
    else:
        valor_descontado = valor_base

    taxa_servico = valor_descontado * taxa_percentual
    total_final = valor_descontado + taxa_servico + couvert
    
    recibo = {
        "rodizio": valor_descontado,
        "taxa_servico": taxa_servico,
        "couvert": couvert,
        "total": total_final
    }
    return recibo


dados = calcular_conta_churrascaria("quinta-feira", valor=99.90, taxa=0.10, couvert=15)

print(f"Conta S/ Taxas: {dados['rodizio']}")
print("Conta C/ Taxas:")
print(f"Rodízio: {dados['rodizio']}")
print(f"Taxa Serviço: {dados['taxa_servico']}")
print(f"Couvert: {dados['couvert']}")
print(f"TOTAL R$: {dados['total']}")