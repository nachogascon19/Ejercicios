class cuentaBancaria:
    def __init__(self, numero_cuenta, saldo = 0):
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto
        print(f"Se depositaron {monto} EU. Saldo actual: {self.saldo} EU")


    def retirar(self, monto):
        if self.saldo >= monto:
            self.saldo -= monto
            print(f"Se retiraron {monto} EU. Saldo actual: {self.saldo} EU")

        else:
            print("Saldo insuficiente")
    
    def mostrar_saldo(self):
        print(f"Saldo actual: {self.saldo} EU")


cuenta = cuentaBancaria("1200", 400)
cuenta.depositar(100)
cuenta.retirar(10)
cuenta.mostrar_saldo()