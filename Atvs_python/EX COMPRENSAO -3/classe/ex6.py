class Agenda:
    def __init__(self, dia, mes, ano, anotacao=""):
        self.dia = dia
        self.mes = mes
        self.ano = ano
        self.anotacao = anotacao

    def validar_data(self):
        if not (1 <= self.mes <= 12):
            return False
        if not (1 <= self.dia <= 31):
            return False
        if self.ano <= 0:
            return False
        return True

    def anotar_tarefa(self, nova_anotacao):
        if self.validar_data():
            self.anotacao = nova_anotacao
            print(f"Tarefa anotada para {self.dia}/{self.mes}/{self.ano}.")
        else:
            print("Erro: Data inválida. A tarefa não pode ser anotada.")

    def mostrar_anotacao(self):
        if self.validar_data():
            print(f"Anotação para {self.dia}/{self.mes}/{self.ano}: {self.anotacao}")
        else:
            print("Erro: Data inválida. Não há anotação para mostrar.")


minha_agenda = Agenda(23, 9, 2025)


minha_agenda.anotar_tarefa("Reunião com o time.")
minha_agenda.mostrar_anotacao()

