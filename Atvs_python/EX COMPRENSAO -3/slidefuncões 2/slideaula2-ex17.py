# exercicio 17 dos slides aula 02 funções

def perfil_pessoa(**kwargs):
    print(f"Data type of argument: {type(kwargs)}")
    for chave, valor in kwargs.items():
        print(f"{chave} is {valor}")


perfil_pessoa(
    Firstname="John",
    Lastname="Wood",
    Email="johnwood@nomail.com",
    Country="Wakanda",
    Age=25,
    Phone="9876543210"
)