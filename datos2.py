
import json # Importa la librería nativa de Python para estructurar, leer y escribir archivos en formato JSON
import os # Importa el módulo del sistema operativo para interactuar con rutas, carpetas y verificar archivos

file_name = "Data_bank.json" # Define una variable global con el nombre del archivo de texto  donde se almacenará la base de datos
limit_file = "config_limites.json"


def save_data(account, last_number):  # Define la función 'save_data' encargada del estado de las cuentas y el último número generado
    
    data_save = { # Crea un diccionario con la información que se va a insertar  al archivo de texto
        "last_account" : last_number,
          "account" : account  # Guarda el último número correlativo de cuenta bancaria bajo la clave 'last_account'
    }
    try: # Inicia un bloque de control de excepciones 
        with open(file_name, "w", encoding="utf-8") as files : # Abre el archivo en modo escritura ("w"), aplicando codificación UTF-8 para admitir tildes o caracteres especiales
            json.dump(data_save, files, indent=4, ensure_ascii= False) # Transforma el diccionario a texto JSON con sangría de 4 espacios y guarda el archivo sin forzar código ASCII (para conservar los caracteres originales)
    except IOError: # Captura errores de entrada/salida (como falta de permisos en el disco o almacenamiento lleno)
        print("Error: No se pudieron guardar los datos en el archivo.")

def load_data (): # Define la función 'load_data' encargada de recuperar la información bancaria guardada al iniciar el programa
    if not os.path.exists(file_name): # Evalúa si el archivo de la base de datos NO existe físicamente en el directorio actual
        return {}, 1000  # Retorna un diccionario de cuentas vacío y el número base 1000 para iniciar el conteo de cuentas nuevas
    try:
        with open(file_name, "r", encoding="utf-8") as files: # Abre el archivo en modo de solo lectura ("r") garantizando la compatibilidad de caracteres con UTF-8
            data = json.load(files) # Interpreta el texto del archivo físico y lo transforma de vuelta en un diccionario de Python
            return data["account"], data["last_account"] # Retorna el diccionario interno de las cuentas y el número correlativo guardado en el archivo
    except (json.JSONDecodeError, KeyError, IOError): # Captura múltiples errores: formato JSON roto, claves inexistentes o fallas de lectura en disco
        print("Archivo de datos corrupto o ilegible ")
        return {}, 1000 # Devuelve valores por defecto (vacío y cuenta inicial) para evitar que el programa colapse y pueda arrancar


    
    


    
    
