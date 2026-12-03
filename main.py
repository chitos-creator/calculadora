"""Parte "gráfica": conecta los botones de la página con la lógica en Python."""
from pyscript import document, window
from pyodide.ffi import create_proxy

from logica import Calculadora

calc = Calculadora()
pantalla = document.getElementById("pantalla")


def pulsar(tecla):
    """Recibe una tecla ("7", "+", "=", "C"...) y actualiza la pantalla."""
    if tecla.isdigit():
        calc.pulsar_digito(tecla)
    elif tecla == ".":
        calc.pulsar_coma()
    elif tecla == "=":
        calc.calcular()
    elif tecla == "C":
        calc.borrar_todo()
    elif tecla == "<":
        calc.borrar_ultimo()
    elif tecla == "±":
        calc.cambiar_signo()
    elif tecla in ("+", "-", "×", "÷"):
        calc.pulsar_operador(tecla)
    # En pantalla mostramos coma decimal, como en España
    pantalla.textContent = calc.pantalla.replace(".", ",")


def al_hacer_clic(evento):
    pulsar(evento.currentTarget.getAttribute("data-tecla"))


# Teclado del ordenador -> teclas de la calculadora
TECLADO = {"*": "×", "/": "÷", "Enter": "=", ",": ".",
           "Backspace": "<", "Escape": "C", "Delete": "C"}


def al_pulsar_tecla(evento):
    tecla = TECLADO.get(evento.key, evento.key)
    if tecla.isdigit() or tecla in ".=C<+-×÷":
        evento.preventDefault()
        pulsar(tecla)


for boton in document.querySelectorAll("button[data-tecla]"):
    boton.addEventListener("click", create_proxy(al_hacer_clic))
window.addEventListener("keydown", create_proxy(al_pulsar_tecla))

# Python ya está listo: quitamos el aviso de "Cargando..."
document.getElementById("cargando").remove()
