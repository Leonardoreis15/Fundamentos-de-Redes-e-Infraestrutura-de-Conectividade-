class Conta:
    def __init__(self, nome, cpf, numero,saldo):
        self.nome = nome
        self.cpf = cpf
        self.numero = numero
        self.saldo = saldo

    
    def depositar(self, valor):
        self.saldo = self.saldo + valor
        print(f"Depósito de R${valor} realizado.")
        self.imprimir_saldo()
        
    
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque de R${valor} realizado.")
        else:
            print("Saldo insuficiente.")
        self.imprimir_saldo()
        
        
    
    
    def imprimir_saldo(self):
        print(f"Saldo atual na conta {self.numero}: R${self.saldo}")

minha_conta = Conta("João Silva", "12345678978", "67 91234-2222", 1000)

minha_conta.imprimir_saldo()


minha_conta.depositar(200.00)


minha_conta.sacar(150.00)


minha_conta.sacar(100.00)
