#Modulo principal dinde se ejecuta el programa
# se importan las funciones necesarias para el funcionamiento del programa
from datos2 import *
from operaciones2 import *
from limpieza import *

def services(account_number):  # Define la función 'services' que recibe el número de cuenta del usuario logueado
    print("\n========== PAGAR SERVICIOS ==========")
    print("1. Luz")  
    print("2. Agua")  #Muestra en la interfaz de consola 
    print("3. Gas")
    print("4. Volver al menú principal")

    service_option = input("\nSeleccione el servicio a pagar: ") # Solicita al usuario que ingrese una opción y guarda la respuesta como texto

    dictionary_services = {"1": "Luz", "2": "Agua", "3": "Gas"} # Diccionario que mapea el número ingresado por el usuario con el nombre real del servicio

    if service_option in dictionary_services:  # Verifica si la opción ingresada por el usuario existe como una clave válida en el diccionario
        service = dictionary_services[service_option] # Obtiene el nombre del servicio correspondiente (Luz, Agua o Gas) usando la opción ingresada
        ref = input(f"\nIngrese el codigo de referencia de {service}: ") # Solicita el código de referencia para el servicio seleccionado
         
        try: # Inicia un bloque de control de excepciones para capturar posibles errores al ingresar el monto
            amount = float(input("Ingrese el valor de la factura: Q")) # Solicita el monto de la factura, convirtiendo la entrada de texto a un número flotante 
            success, message = pay_services(account_number, service, ref, amount)# Llama a la función de pagos y desempaqueta el resultado ***
            if success: # Evalúa si la función 'pay_services' procesó la transacción de manera exitosa (True)
                print(f"\n¡Pago exitoso!") # Imprime una confirmación de que la operación fue aprobada
                print(message) # Muestra el resumen de la transacción generado por la función
                print(f"\nSe ha pagado Q{amount} por el servicio seleccionado.") # Imprime una línea adicional reafirmando el monto descontado y el servicio pagado
            else:
                # Si falló por saldo insuficiente o monto menor a 0, mostrara el error
                print(message)
            
        except ValueError:  #Captura el error en caso de que el usuario ingrese letras o caracteres no numéricos en el monto
            print("\nDebes ingresar un valor numerico") #Muestra una advertencia al usuario indicando que el valor ingresado no es válido para el monto de la factura

       
    elif service_option == "4":  # Evalúa si el usuario seleccionó explícitamente la opción de salida (4)
        print("\nVolviendo al menú principal...") # Imprime un mensaje indicando que el sistema lo redirigirá al menú anterior
        
    else: # Se ejecuta si el usuario ingresó cualquier valor que no sea 1, 2, 3 o 4
        print("\nOpción no válida. Por favor, seleccione una opción válida.") # Notifica al usuario que la entrada no corresponde a ninguna acción del sistema

    wait_for_user() # llama a la función 'wait_for_user' para pausar la ejecución y esperar a que el usuario presione una tecla antes de continuar
    clear() # Llama a la función 'clear' para limpiar la pantalla de la consola

def menu_privado(account_number): # Define la función 'menu_privado' que gestiona el menú del cliente tras iniciar sesión
    user_name = accounts[account_number]["nombre"].upper() # Consulta el nombre del cliente en el diccionario 'accounts' y lo convierte a letras mayúsculas
    while True: # Inicia un ciclo para mantener al usuario dentro del menú hasta que decida salir
        print("\n==============================================")
        print(f"============== BIENVENIDO, {user_name} ===============")
        print("==============================================")
        print("1. Consignar dinero a una cuenta")
        print("2. Retirar dinero")
        print("3. Pagar servicios")   #Muestra la interfas y las opciones disponibles para el cliente logueado en el sistema
        print("4. Mostrar movimientos")
        print("5. Cerrar sesión")
        option = input("\nSelecione una opción: ")

        if option == "1": # Evalúa si el usuario seleccionó la opción 1 (Consignar dinero)
            
            print("========== CONSIGNAR DINERO ==========")
            account_dest = input("Ingresa el numero de cuenta de destino: ") # Solicita el número de la cuenta bancaria que va a recibir los fondos
            try: # Inicia un bloque de control de excepciones para manejar errores de entrada en el dinero

                amount = float(input("Ingrese el monto a consignar: ")) # Solicita la cantidad de dinero, transformando el texto ingresado en un número decimal
                success, message = deposit(account_dest, amount) # Llama a la función 'deposit' pasándole el destino y el monto; guarda el resultado en dos variables ***
                print("\n=== RESUMEN DE LA TRANSACCIÓN ===") 
                print(message) # Imprime la confirmación o el mensaje de error devuelto por la función 'deposit'

            except ValueError: # Captura el error específico en caso de que el usuario introduzca caracteres no numéricos en el monto
                
                print("\nError: Debes introducir un valor numérico.")# Muestra un mensaje advirtiendo que la cantidad debe tener un formato numérico

            wait_for_user()
            clear()

        elif option == "2": # Evalúa si el usuario seleccionó la opción 2 (Retirar dinero)
            print("========== RETIRAR DINERO ==========")
            try: # Inicia un bloque de control de excepciones 
                amount = float(input("Ingrese el monto a retirar: ")) # Pide al usuario la cantidad que desea retirar, transformándola a tipo decimal (float)
                success, message = withdrawal(account_number, amount) # Llama a la función de retiros pasándole su propia cuenta y la suma
                print(message) # Despliega el informe final o la advertencia devuelta por la función "withdrawal"
            except ValueError: # Captura el error específico en caso de que el usuario introduzca caracteres no numéricos en el monto
                print("\nError: Debes introducir un valor numérico.") # Muestra un mensaje advirtiendo que la cantidad debe tener un formato numérico

            wait_for_user()
            clear()

        elif option == "3" : # Evalúa si el usuario seleccionó la opción 3 (Pagar servicios)
            services(account_number) # Invoca a la función 'services'
        
            clear()

        elif option == "4" :# Evalúa si el usuario seleccionó la opción 4 (Mostrar movimientos)
            print("========== HISTORIAL DE MOVIMIENTOS ==========")
            activity = account_activity(account_number) # Llama a la función 'account_activity' para recuperar la lista de transacciones de esta cuenta
            for mov in activity: # Inicia un ciclo que recorre individualmente cada registro del historial obtenido
                print(f"• {mov}") # Imprime el detalle del movimiento precedido por una viñeta

            wait_for_user()
            clear()

        elif option == "5" : # Evalúa si el usuario seleccionó la opción 5 (Cerrar sesión)
            print("Cerrando sesión................")
            break # Rompe el bucle para salir del menú privado y regresar al menú principal público
        
        else: # Se ejecuta si el usuario tipea un valor fuera del rango comprendido entre el 1 y el 5
            print("Ingrese una opción valida")
            clear()

def menu_principal_publico(): # Define la función del menú principal y público, accesible antes de iniciar sesión
    while True: # Inicia un ciclo para mantener al usuario en el menú principal hasta que decida salir
        print("\n==============================================")
        print("========== BIENVENIDO AL BANCO ACME ==========")
        print("==============================================")
        print("1. Registrarse (Crear cuenta nueva)")
        print("2. Consignar dinero a una cuenta")   #Muestra la interfas y las opciones disponibles para el cliente antes de iniciar sesión en el sistema
        print("3. Ingresar al Cajero (Iniciar Sesión)")
        print("4. Salir del sistema")
        print("==============================================")
        option = input("\nSeleccione una opción: ")

        if option == "1": # Evalúa si el usuario ingresó la opción 1 (Registrarse)
            print("\n========== CREAR CUENTA ==========")
            doc = input("Ingrese su numero de identificacion: ") # Pide el documento de identidad del usuario  y lo guarda en 'doc'
            nam = input("Ingresa tu Nombre: ")  # Solicita el nombre completo del nuevo cliente y lo almacena en la variable 'nam'
            pas = input("Ingresa tu contraseña: ") # Pide al usuario que defina una contraseña y la guarda en la variable 'pas'
            
            if not doc or not nam or not pas: # Valida si alguna de las tres entradas de texto quedó vacía (sin caracteres)
                print("\nError: Ningún campo puede quedar vacío.") # Informa al usuario que todos los datos solicitados son obligatorios
                continue # Utiliza 'continue' para saltar el resto del código y reiniciar el menú principal
                
            new_account = create_an_account(nam, doc, pas) # Llama a la función 'create_an_account' para registrar los datos y generar el número de cuenta

            print(f"\nCuenta ingresada correctamente, su numero de cuenta es: {new_account}") # Imprime un mensaje confirmando el éxito del registro y mostrando la cuenta asignada
            print("Guarda este número, lo necesitarás para iniciar sesión.")
            
            wait_for_user()
            clear()
            

        elif option == "2": # Evalúa si el usuario ingresó la opción 2 (Consignar dinero)
            print("\n========== CONSIGNAR DINERO ==========")
            account_number = input("\nIngresa el numero de cuenta de destino: ") # Pide el número de cuenta bancaria del destinatario que recibirá los fondos
            try: # Inicia un bloque de control de excepciones para manejar errores de entrada en el dinero
                amount = float(input("Ingrese el monto a consignar: ")) # Solicita la cantidad de dinero, transformando el texto ingresado en un número decimal
                success, message = deposit(account_number, amount) # Llama a la función de retiros pasándole su propia cuenta y la suma
                print("\n=== RESUMEN DE LA TRANSACCIÓN ===")
                print(message) # Imprime la confirmación o el mensaje de error devuelto por la función 'deposit'
            except ValueError: # Captura el error específico en caso de que el usuario introduzca caracteres no numéricos en el monto
                print("\n Error: Debes introducir un valor numérico.")
            
            wait_for_user()
            clear()

        elif option == "3": # Evalúa si el usuario ingresó la opción 3 (Iniciar Sesión)
            print("\n========== INICIAR SESIÓN ==========")
            account = input("ingrese su numero de cuenta: ") # Pide al cliente el número de cuenta que le fue asignado al registrarse
            pas = input("Ingrese su contraseña: ")  # Solicita la clave correspondiente a dicha cuenta

            if authenticate(account, pas): # Envía la cuenta y clave a la función 'authenticate' para verificar si coinciden
                print("\n ----->  Autenticación correcta .")
                menu_privado(account) # Concede el acceso invocando la función 'menu_privado' con su número de cuenta
            else:
                print("\n Datos incorrectos, Acceso denegado.") # Muestra una advertencia de rechazo por motivos de seguridad

            clear()

        elif option == "4": # Evalúa si el usuario ingresó la opción 4 (Salir del sistema)
            print("\nSaliendo del sistema................")
            break # Rompe el ciclo
        
        else: # Se ejecuta cuando el usuario tipea una opción inválida (diferente a 1, 2, 3 o 4)
            print("\nIngrese una opción valida")

        
menu_principal_publico() # Llama la funcion para arrancar el programa


        
        
