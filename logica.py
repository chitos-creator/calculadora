"""Lógica de la calculadora, en Python puro (sin nada del navegador).

Así se puede probar en tu ordenador con `python logica.py` y la
página web (main.py) solo se encarga de los botones y la pantalla.
"""


class Calculadora:
    def __init__(self):
        self.borrar_todo()

    def borrar_todo(self):
        self.pantalla = "0"      # lo que se ve en la pantalla
        self.acumulado = None    # primer número de la operación
        self.operador = None     # "+", "-", "×" o "÷"
        self.nuevo_numero = True # el próximo dígito empieza un número nuevo

    def pulsar_digito(self, digito):
        if self.pantalla == "Error":
            self.borrar_todo()
        if self.nuevo_numero or self.pantalla == "0":
            self.pantalla = digito
            self.nuevo_numero = False
        else:
            self.pantalla += digito

    def pulsar_coma(self):
        if self.pantalla == "Error":
            self.borrar_todo()
        if self.nuevo_numero:
            self.pantalla = "0."
            self.nuevo_numero = False
        elif "." not in self.pantalla:
            self.pantalla += "."

    def borrar_ultimo(self):
        if self.nuevo_numero or self.pantalla == "Error":
            return
        self.pantalla = self.pantalla[:-1] or "0"
        if self.pantalla == "-":
            self.pantalla = "0"

    def cambiar_signo(self):
        if self.pantalla not in ("0", "Error"):
            if self.pantalla.startswith("-"):
                self.pantalla = self.pantalla[1:]
            else:
                self.pantalla = "-" + self.pantalla

    def pulsar_operador(self, operador):
        if self.pantalla == "Error":
            return
        # Si ya había una operación pendiente, la resolvemos primero (2 + 3 + ...)
        if self.operador and not self.nuevo_numero:
            self.calcular()
            if self.pantalla == "Error":
                return
        self.acumulado = float(self.pantalla)
        self.operador = operador
        self.nuevo_numero = True

    def calcular(self):
        if self.operador is None or self.pantalla == "Error":
            return
        a = self.acumulado
        b = float(self.pantalla)
        if self.operador == "+":
            resultado = a + b
        elif self.operador == "-":
            resultado = a - b
        elif self.operador == "×":
            resultado = a * b
        elif self.operador == "÷":
            if b == 0:
                self.borrar_todo()
                self.pantalla = "Error"
                return
            resultado = a / b
        self.pantalla = formatear(resultado)
        self.acumulado = None
        self.operador = None
        self.nuevo_numero = True


def formatear(numero):
    """Quita decimales sobrantes: 5.0 -> "5", 0.1 + 0.2 -> "0.3"."""
    numero = round(numero, 10)
    if numero == int(numero) and abs(numero) < 1e15:
        return str(int(numero))
    return str(numero)


if __name__ == "__main__":
    # Pequeñas pruebas: python logica.py
    def probar(teclas, esperado):
        c = Calculadora()
        for t in teclas:
            if t.isdigit():
                c.pulsar_digito(t)
            elif t == ".":
                c.pulsar_coma()
            elif t == "=":
                c.calcular()
            elif t == "C":
                c.borrar_todo()
            elif t == "<":
                c.borrar_ultimo()
            elif t == "±":
                c.cambiar_signo()
            else:
                c.pulsar_operador(t)
        estado = "OK " if c.pantalla == esperado else "MAL"
        print(f"{estado} {' '.join(teclas):<22} -> {c.pantalla} (esperado {esperado})")
        return c.pantalla == esperado

    pruebas = [
        (list("2+3="), "5"),
        (list("7-10="), "-3"),
        (["6", "×", "7", "="], "42"),
        (["1", "÷", "4", "="], "0.25"),
        (["1", "÷", "0", "="], "Error"),
        (list("0.1+0.2="), "0.3"),
        (list("2+3+4="), "9"),
        (list("12<"), "1"),
        (["5", "±"], "-5"),
        (list("2+3=C"), "0"),
        (list("1..5"), "1.5"),
    ]
    ok = all([probar(t, e) for t, e in pruebas])
    print("Todas las pruebas pasan" if ok else "Hay pruebas que fallan")
