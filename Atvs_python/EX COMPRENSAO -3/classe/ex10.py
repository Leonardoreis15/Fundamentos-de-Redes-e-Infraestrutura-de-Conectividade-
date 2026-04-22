class NF:
    def __init__(self, numero, tipo, serie, cnpj, razao_social, data, icms, frete, ipi, valor_produto):
        self.numero = numero
        self.tipo = tipo
        self.serie = serie
        self.cnpj = cnpj
        self.razao_social = razao_social
        self.data = data
        self.icms = icms
        self.frete = frete
        self.ipi = ipi
        self.valor_produto = valor_produto
        self.valor_total = 0

    def obter_numero(self):
        return self.numero

    def obter_data_emissao(self):
        return self.data

    def alterar_razao_social(self, nova_razao_social):
        self.razao_social = nova_razao_social

    def calcular_valor_total(self):
        self.valor_total = self.valor_produto + self.frete + self.icms + self.ipi
        return self.valor_total

# Exemplo de uso
minha_nf = NF(12345, "Saída", 1, "11.222.333/0001-44", "Empresa ABC", "23/09/2025", 50.00, 20.00, 10.00, 300.00)

print(f"Número da NF: {minha_nf.obter_numero()}")
print(f"Data de Emissão: {minha_nf.obter_data_emissao()}")

# Calculando o valor total
valor_total_nf = minha_nf.calcular_valor_total()
print(f"Valor total da NF: R${valor_total_nf:.2f}")

# Alterando a razão social
minha_nf.alterar_razao_social("Nova Razão Social Ltda.")
print(f"Nova Razão Social: {minha_nf.razao_social}")