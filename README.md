# Calculadora en Python 🧮

Calculadora sencilla hecha en **Python** que funciona directamente en el navegador gracias a [PyScript](https://pyscript.net).

## Archivos

| Archivo | Qué hace |
|---|---|
| `index.html` | La página: pantalla y botones. Carga PyScript y nuestro `main.py`. |
| `style.css` | Colores y forma de la calculadora. |
| `logica.py` | Las cuentas, en Python puro. Se puede probar con `python logica.py`. |
| `main.py` | Une los botones (y el teclado) con la lógica y actualiza la pantalla. |
| `pyscript.toml` | Le dice a PyScript que copie `logica.py` para poder importarlo. |

## Probarla en tu ordenador

Los navegadores no dejan cargar Python desde un archivo abierto con doble clic, así que hay que levantar un pequeño servidor:

```bash
python -m http.server 8000
```

y abrir <http://localhost:8000>. La primera vez tarda unos segundos en cargar Python.

## Publicarla en la web

En GitHub: **Settings → Pages → Source: Deploy from a branch → `main` / `(root)`**. En un par de minutos estará en `https://<tu-usuario>.github.io/<repositorio>/`.
