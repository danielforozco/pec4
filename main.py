from fastapi import FastAPI

# 1. Instanciamos la aplicación (nuestro Servidor Central)
app = FastAPI()

# 2. Usamos un 'Decorador' para definir la ruta.
# Le estamos diciendo a la aplicación: "Si alguien hace una petición GET
# a la ruta raíz ('/'), ejecuta inmediatamente la función que está debajo".
@app.get("/")
def enviar_saludo():
    # FastAPI convertirá automáticamente este diccionario de Python
    # en formato JSON (el formato estándar de intercambio en la web)
    return {"mensaje": "¡Hola Mundo! Tu primera API está oficialmente viva."}

# 3. Otra ruta diferente
@app.get("/estado")
def comprobar_estado():
    return {"status": "OK", "servidor": "Funcionando al 100%"}