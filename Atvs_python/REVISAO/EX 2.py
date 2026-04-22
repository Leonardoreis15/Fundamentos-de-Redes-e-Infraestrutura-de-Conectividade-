class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    
    def depositar(self, valor):
        self.saldo = self.saldo + valor
        print("Depósito de " + str(valor) + " realizado. Novo saldo: " + str(self.saldo))
    
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo = self.saldo - valor
            print("Saque de " + str(valor) + " realizado. Novo saldo: " + str(self.saldo))
        else:
            print("Saldo insuficiente.")

minha_conta = ContaBancaria("José", 1000)
minha_conta.depositar(500)
minha_conta.sacar(200)
minha_conta.sacar(2000) 