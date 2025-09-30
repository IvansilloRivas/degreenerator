import os

def modificar_ini(ruta_archivo):
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        contenido = f.read()

    # Paso 1: ps-t0 → ps-t6
    contenido = contenido.replace("ps-t0", "ps-t6")

    # Paso 2: ps-t1 → ps-t0
    contenido = contenido.replace("ps-t1", "ps-t0")

    # Paso 3: ps-t2 → ps-t1
    contenido = contenido.replace("ps-t2", "ps-t1")

    with open(ruta_archivo, "w", encoding="utf-8") as f:
        f.write(contenido)

def procesar_carpeta(carpeta="."):
    for root, dirs, files in os.walk(carpeta):  # ahora recorre subcarpetas
        for archivo in files:
            if archivo.endswith(".ini"):
                ruta = os.path.join(root, archivo)
                modificar_ini(ruta)
                print(f"Archivo modificado: {ruta}")

if __name__ == "__main__":
    procesar_carpeta(".")
