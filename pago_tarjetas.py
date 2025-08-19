class TarjetaCredito:
    # Lista para registrar todas las instancias
    _instancias = []

    def __init__(self, limite_credito, intereses, saldo_pagar=0.0):
        self.saldo_pagar = float(saldo_pagar)
        self.limite_credito = float(limite_credito)
        self.intereses = float(intereses)
        TarjetaCredito._instancias.append(self)

    def compra(self, monto):
        monto = float(monto)
        if monto <= 0:
            print("Monto de compra inválido.")
            return self
        if self.saldo_pagar + monto > self.limite_credito:
            print("Tarjeta Rechazada, has alcanzado tu límite de crédito")
            return self
        self.saldo_pagar += monto
        return self 

    def pago(self, monto):
        monto = float(monto)
        if monto <= 0:
            print("Monto de pago inválido.")
            return self
        self.saldo_pagar -= monto
        if self.saldo_pagar < 0:
            self.saldo_pagar = 0.0
        return self  


    def mostrar_info_tarjeta(self):
        print(f"Saldo a Pagar: ${self.saldo_pagar:.2f}")
        return self  
    

    def cobrar_interes(self):
        if self.saldo_pagar > 0:
            self.saldo_pagar += self.saldo_pagar * self.intereses
        return self  
    
    @classmethod
    def imprimir_todas(cls):
        if not cls._instancias:
            print("No hay tarjetas registradas.")
            return
        for i, t in enumerate(cls._instancias, start=1):
            print(f"Tarjeta #{i} -> Límite: ${t.limite_credito:.2f}, Interés: {t.intereses:.4f}, Saldo: ${t.saldo_pagar:.2f}")

t1 = TarjetaCredito(limite_credito=1000, intereses=0.02)
t2 = TarjetaCredito(limite_credito=1500, intereses=0.03)
t3 = TarjetaCredito(limite_credito=500, intereses=0.05)

t1.compra(200).compra(150).pago(100).cobrar_interes().mostrar_info_tarjeta()

t2.compra(300).compra(400).compra(250).pago(200).pago(100).cobrar_interes().mostrar_info_tarjeta()

t3.compra(100).compra(120).compra(90).compra(80).compra(200).mostrar_info_tarjeta()

TarjetaCredito.imprimir_todas()