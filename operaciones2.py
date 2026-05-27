from datos2 import * # Importa todas las funciones, variables o clases definidas en el archivo 'datos2'
import datetime
import json

accounts = {} # Inicializa un diccionario global vacío  para centralizar la información de todas las cuentas bancarias
last_num = 1000 # Define un número entero base que servirá como punto de partida correlativo para la generación de cuentas
accounts,last_num = load_data () # Llama a la función 'load_data' para recuperar la base de datos del archivo JSON y actualiza las dos variables globales
limit_file = "config_limites.json"
limit = {}


def limites(last_number):
    
    limit[last_number] = {

        "Limite_diario_retiro" : 10000,
        "limite_diario_pago" : 5000
    }

    try: # Inicia un bloque de control de excepciones 
        with open(limit_file, "w", encoding="utf-8") as files : # Abre el archivo en modo escritura ("w"), aplicando codificación UTF-8 para admitir tildes o caracteres especiales
            json.dump(limit, files, indent=4, ensure_ascii= False) # Transforma el diccionario a texto JSON con sangría de 4 espacios y guarda el archivo sin forzar código ASCII (para conservar los caracteres originales)
    except IOError: # Captura errores de entrada/salida (como falta de permisos en el disco o almacenamiento lleno)
        print("Error: No se pudieron guardar los datos en el archivo.")



def create_an_account(nam,doc,pas): # Define la función 'create_an_account' que registra a un nuevo usuario usando su nombre, identificación y clave
    global last_num # Indica a la función que debe modificar la variable global 'last_num' 
    last_num +=1 # Incrementa en una unidad el contador correlativo para asignarle un número único al nuevo cliente
    account_number_str = str(last_num) # Convierte el nuevo número de cuenta a una cadena de texto (string) para que pueda operar de manera óptima como clave

    accounts[account_number_str]={ # Crea un nuevo registro dentro del diccionario de cuentas usando el número generado como llave de acceso
        "documento": doc,
        "nombre": nam, # Almacenando el nombre, documento y clave del cliente bajo las claves 'nombre', 'documento' y 'clave' respectivamente
        "clave": pas,
        "saldo": 0.0,
        "movimientos":[f"Creacion de cuenta, Saldo inicial : Q00.00"] # Inicializa una lista bajo la clave 'movimientos' con el registro histórico de apertura de la cuenta

    }
    limites(last_num)
    save_data(accounts,last_num) # Invoca a la función 'save_data' transfiriéndole el diccionario actualizado y el último número correlativo para guardarlos
    return account_number_str # Retorna el número de cuenta recién generado en formato texto para que el sistema se lo pueda mostrar al usuario

def deposit(account_number, amount): # Define la función 'deposit' que recibe el número de cuenta de destino y la cantidad de dinero a ingresar
    
    if account_number not in accounts: # Verifica si el número de cuenta ingresado por el usuario NO se encuentra registrado dentro del diccionario global 'accounts'
        return False, "\n La cuenta de destino no existe." # Retorna el estado de la operación en falso (False) acompañado de un mensaje indicando que el destino es inválido
    
    if amount <= 0: # Evalúa si la cantidad de dinero ingresada es igual o menor a cero
        return False, "\n El monto a consignar debe ser mayor a 0." # Retorna el estado en falso (False) junto con una alerta indicando que la suma debe ser obligatoriamente positiva
    
    accounts[account_number]["saldo"] += amount # Accede al campo 'saldo' de la cuenta seleccionada e incrementa su valor sumándole el monto depositado
    accounts[account_number]["movimientos"].append(f"Consignación recibida: +Q{amount}") # Añade un nuevo registro de texto a la lista de 'movimientos' de esa cuenta detallando el dinero recibido
    
    save_data(accounts, last_num)  # Invoca a la función 'save_data' pasándole el diccionario y el último contador para actualizar el archivo JSON 

    
    transaction_summary = f"Monto: Q{amount} | Nuevo Saldo: Q{accounts[account_number]['saldo']}" # Construye una cadena de texto que resume los datos clave del depósito (el monto operado y el saldo resultante)
    return True, transaction_summary # Retorna el estado de la operación en verdadero (True) junto con el texto resumen para confirmar que fue exitosa

def authenticate(account_number, pas): # Define la función 'authenticate' para verificar las credenciales de un usuario mediante su cuenta y contraseña
   
    if account_number in accounts and accounts[account_number]["clave"] == pas: # Evalúa en una sola línea si la cuenta existe en el diccionario global y si la clave asociada coincide con la ingresada
        return True # Retorna el valor lógico verdadero (True) confirmando que las credenciales son válidas y correctas
    return False  # Se ejecuta de forma automática si la condición del 'if' no se cumplió (cuenta no existente o clave errónea)

def withdrawal(account_number, amount): # Define la función 'withdrawal' encargada de procesar la extracción de efectivo de una cuenta bancaria específica

    if amount <= 0: # Comprueba si la cantidad solicitada para el retiro es igual o menor a cero, impidiendo montos inválidos o negativos
        return False, "\nEl monto a retirar debe ser mayor a 0." # Detiene la función retornando un estado fallido (False) con una advertencia sobre el valor numérico requerido
        
    current_balance = accounts[account_number]["saldo"] # Extrae el saldo disponible actual de la cuenta del usuario en el diccionario y lo almacena de manera temporal
    
    if amount > current_balance: # Compara si el monto que el cliente desea retirar supera los fondos disponibles que posee en su saldo actual
        return False, f"\n Saldo insuficiente. Tu saldo actual es: Q{current_balance}" # Retorna el estado en falso (False) adjuntando un mensaje que detalla la falta de fondos y expone su saldo real
        
    accounts[account_number]["saldo"] -= amount # Accede directamente al campo 'saldo' del usuario y le resta la cantidad de dinero retirada de forma exitosa
    accounts[account_number]["movimientos"].append(f"Retiro en cajero: -Q{amount}") # Registra una nueva línea informativa dentro de la lista de 'movimientos' de la cuenta indicando el débito realizado
    
    save_data(accounts, last_num)  # Invoca a la función 'save_data' actualizando el archivo JSON para que los cambios queden grabados permanentemente
    summary = f"Retirado: Q{amount} | Saldo restante: Q{accounts[account_number]['saldo']}" # Elabora una cadena de texto a modo de recibo que contiene el monto debitado y el balance
    return True, summary # Retorna verdadero (True) validando el éxito de la transacción, junto con el texto resumen de la operación

#def pagos_diarios (amount,account_number):
#    operacionesDiarias = datetime.now()
#    if 



def pay_services(account_number, service, reference, amount): # Define la función 'pay_services' que gestiona el débito para el pago de facturas de servicios 
    
    if amount <= 0: # Evalúa si la cantidad monetaria ingresada para la factura es menor o igual a cero, lo cual es inválido
        return False, "\n El monto del service debe ser mayor a 0." # Frena la ejecución retornando un estado fallido (False) con una notificación de error sobre el monto requerido
        
    current_balance = accounts[account_number]["saldo"] # Extrae el saldo actual disponible del cliente desde el diccionario global y lo almacena de forma temporal
    
    if amount > current_balance: # Valida si el costo total de la factura a cancelar excede la cantidad de dinero que el cliente posee en su cuenta
        return False, f"\n Saldo insuficiente para pagar la factura. Saldo actual: Q{current_balance}" # Cancela el proceso devolviendo un estado en falso (False) junto a una alerta informativa con el saldo real actual
 
    accounts[account_number]["saldo"] -= amount # Accede directamente al campo 'saldo' del usuario y le descuenta el valor exacto cobrado por la factura del servicio
    accounts[account_number]["movimientos"].append(f"Pago Servicio ({service}) - Ref: {reference}: -Q{amount}") # Añade un nuevo renglón de texto a la lista de 'movimientos' especificando el servicio pagado, su código de referencia y el dinero debitado

    save_data(accounts, last_num)  # Invoca a la función 'save_data' para sobreescribir el archivo JSON físico en el disco con los saldos e historiales actualizados
    
    summary = f"Servicio: {service} | Ref: {reference} | Pagado: Q{amount} | Nuevo Saldo: Q{accounts[account_number]['saldo']}" # Estructura una cadena de texto a modo de comprobante final de pago que reúne el tipo de servicio, la referencia, el monto y el nuevo saldo
    return True, summary # Retorna un valor lógico verdadero (True) confirmando que la transacción se procesó con éxito, junto al comprobante resumen






def account_activity(account_number): # Define la función 'account_activity' encargada de recuperar la lista histórica de operaciones asociadas a un cliente
   
    return accounts[account_number]["movimientos"] # Accede al diccionario global 'accounts' empleando el número de cuenta y retorna íntegramente la lista almacenada bajo la clave 'movimientos'






