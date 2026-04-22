class Aluno:
    def __init__(self, nome, curso, tempoSemDormir):
        self.nome = nome
        self.curso = curso
        self.tempoSemDormir = tempoSemDormir

    def estudar(self, horas_estudo):
        self.tempoSemDormir = self.tempoSemDormir + horas_estudo
        print("Estudou por", horas_estudo, "horas.")
    
    def dormir(self, horas_sono):
        self.tempoSemDormir = self.tempoSemDormir - horas_sono
        print("Dormiu por", horas_sono, "horas.")

meu_aluno = Aluno("João", "Engenharia", 0)
print("Tempo sem dormir inicial:", meu_aluno.tempoSemDormir, "horas.")

meu_aluno.estudar(5)
meu_aluno.dormir(3)
meu_aluno.estudar(2)

print("Tempo sem dormir final:", meu_aluno.tempoSemDormir, "horas.")