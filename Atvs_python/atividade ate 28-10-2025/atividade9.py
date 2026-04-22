def conta(saldo,saque):
    try:
        if saque > saldo:
            raise RuntimeError("Saldo insuficiente para realizar o saque.")
        elif saque <= saldo :
            saldo = saldo - saque
            print(f"seu novo saldo é {saldo}")

    except RuntimeError as saldoerrado:
        print(saldoerrado)
    
conta(2100,2000)
