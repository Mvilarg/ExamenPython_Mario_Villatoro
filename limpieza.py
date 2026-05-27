import os # Importa el módulo del sistema operativo para ejecutar comandos 
import time # Importa la librería de control de tiempo para poder aplicar pausas en la ejecución

def clear() : # Define la función 'clear' que limpia la consola para mantener una interfaz gráfica limpia

    time.sleep(1) # Detiene la ejecución del programa durante exactamente 1 segundo para que el usuario logre leer el último mensaje
    
    if os.name == 'nt': # Evalúa si el sistema operativo donde corre el script es Windows (identificado internamente como 'nt')
        os.system('cls') # Ejecuta el comando nativo de Windows 'cls' para limpiar toda la pantalla de la consola

    else: # Se ejecuta si el sistema operativo es cualquier otro (como macOS o Linux)
        os.system('clear') # Ejecuta el comando 'clear' para limpiar toda la pantalla de la consola

def wait_for_user(): # Define la función 'wait_for_user' que frena el flujo del programa hasta que el usuario decida avanzar

    input("\nPresiona la tecla Enter para continuar...") # Muestra un mensaje en pantalla y congela la terminal en espera de que el usuario pulse la tecla 'Enter'



