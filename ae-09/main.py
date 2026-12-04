
from machine import Pin, I2C
from vl53l0x import VL53L0X
import network
import socket
import time
import dht

# ==========================================
# CONFIGURACION DEL RELEVADOR
# ==========================================

ON = 0
OFF = 1

relevador = Pin(2, Pin.OUT, value=OFF)

# ==========================================
# CONFIGURACION DEL SENSOR DHT11
# ==========================================

sensor_dht = dht.DHT11(Pin(4))

# Si utilizas DHT22 cambia la linea anterior:
# sensor_dht = dht.DHT22(Pin(4))

temperatura = "Sin datos"
humedad = "Sin datos"
ultimo_dht = None

# ==========================================
# CONFIGURACION DEL SENSOR VL53L0X
# ==========================================

i2c = I2C(0,
          scl=Pin(22),
          sda=Pin(21),
          freq=100000)

print("Dispositivos I2C:", i2c.scan())

sensor_distancia = None

try:
    sensor_distancia = VL53L0X(i2c)
    print("VL53L0X inicializado correctamente")

except Exception as error:
    print("Error al iniciar VL53L0X:", error)

# ==========================================
# CONFIGURACION WIFI
# ==========================================

ssid = "NOMBRE_WIFI"
password = "CONTRASENA_WIFI"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)

if not wlan.isconnected():

    print("Conectando a WiFi...")
    wlan.connect(ssid, password)

    inicio = time.ticks_ms()

    while not wlan.isconnected():

        time.sleep(1)

        if time.ticks_diff(time.ticks_ms(), inicio) > 20000:
            raise RuntimeError("No se pudo conectar al WiFi")

print("Conexion establecida")
print("Direccion IP:", wlan.ifconfig()[0])

# ==========================================
# MEDICION DE DISTANCIA
# ==========================================

def medir_distancia():

    try:

        if sensor_distancia is None:
            return "No disponible"

        distancia = sensor_distancia.read() / 10

        return str(round(distancia, 1)) + " cm"

    except Exception as error:

        print("Error VL53L0X:", error)

        return "Error del sensor"

# ==========================================
# MEDICION DE TEMPERATURA Y HUMEDAD
# ==========================================

def medir_ambiente():

    global temperatura, humedad, ultimo_dht

    ahora = time.ticks_ms()

    # Evitar mediciones demasiado frecuentes
    if ultimo_dht is None or \
       time.ticks_diff(ahora, ultimo_dht) >= 3000:

        ultimo_dht = ahora

        try:

            sensor_dht.measure()

            temperatura = str(sensor_dht.temperature()) + " °C"

            humedad = str(sensor_dht.humidity()) + " %"

        except Exception as error:

            print("Error DHT:", error)

            temperatura = "Error"
            humedad = "Error"

    return temperatura, humedad

# ==========================================
# PAGINA WEB
# ==========================================

def pagina_web():

    distancia = medir_distancia()

    temperatura_actual, humedad_actual = medir_ambiente()

    if relevador.value() == ON:

        estado = "ENCENDIDO"
        color = "#22c55e"

    else:

        estado = "APAGADO"
        color = "#ef4444"

    html = """
    <!DOCTYPE html>
    <html lang="es">

    <head>

        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1">

        <meta http-equiv="refresh" content="3">

        <title>ESP32 IoT Dashboard</title>

        <style>

            body {
                background: #0f172a;
                color: white;
                font-family: Arial, sans-serif;
                text-align: center;
                margin: 0;
                padding: 20px;
            }

            h1 {
                color: #38bdf8;
                font-size: 32px;
            }

            h2 {
                font-size: 21px;
            }

            .contenedor {
                max-width: 750px;
                margin: auto;
            }

            .tarjeta {
                background: #1e293b;
                padding: 25px;
                margin: 15px 0;
                border-radius: 15px;
            }

            .sensores {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 15px;
            }

            .sensores .tarjeta {
                margin: 0;
            }

            .distancia {
                color: #38bdf8;
                font-size: 45px;
                font-weight: bold;
            }

            .temperatura {
                color: #fb923c;
                font-size: 35px;
                font-weight: bold;
            }

            .humedad {
                color: #2dd4bf;
                font-size: 35px;
                font-weight: bold;
            }

            button {
                padding: 15px 25px;
                border: none;
                border-radius: 8px;
                color: white;
                font-size: 18px;
                cursor: pointer;
                margin: 5px;
            }

            .on {
                background: #16a34a;
            }

            .off {
                background: #dc2626;
            }

            form {
                display: inline-block;
            }

            footer {
                color: #94a3b8;
                padding: 15px;
            }

            @media(max-width: 480px) {

                .sensores {
                    grid-template-columns: 1fr;
                }

                h1 {
                    font-size: 26px;
                }
            }

        </style>

    </head>

    <body>

        <div class="contenedor">

            <h1>ESP32 IoT Dashboard</h1>

            <p>Sistema de monitoreo y control remoto</p>

            <div class="tarjeta">

                <h2>Sensor VL53L0X</h2>

                <p>Distancia detectada</p>

                <div class="distancia">
                    VALOR_DISTANCIA
                </div>

            </div>

            <div class="sensores">

                <div class="tarjeta">

                    <h2>Temperatura</h2>

                    <p>Temperatura ambiental</p>

                    <div class="temperatura">
                        VALOR_TEMPERATURA
                    </div>

                </div>

                <div class="tarjeta">

                    <h2>Humedad</h2>

                    <p>Humedad relativa</p>

                    <div class="humedad">
                        VALOR_HUMEDAD
                    </div>

                </div>

            </div>

            <div class="tarjeta">

                <h2>Control del relevador</h2>

                <p style="color: COLOR_ESTADO;">
                    ESTADO_RELEVADOR
                </p>

                <form action="/on" method="POST">

                    <button class="on">
                        Encender
                    </button>

                </form>

                <form action="/off" method="POST">

                    <button class="off">
                        Apagar
                    </button>

                </form>

            </div>

            <footer>

                <p>Arquitectura de Computadoras</p>

                <p>ESP32 - MicroPython - Ngrok</p>

            </footer>

        </div>

    </body>

    </html>
    """

    html = html.replace(
        "VALOR_DISTANCIA", distancia
    )

    html = html.replace(
        "VALOR_TEMPERATURA", temperatura_actual
    )

    html = html.replace(
        "VALOR_HUMEDAD", humedad_actual
    )

    html = html.replace(
        "ESTADO_RELEVADOR", estado
    )

    html = html.replace(
        "COLOR_ESTADO", color
    )

    return html

# ==========================================
# CREACION DEL SERVIDOR WEB
# ==========================================

servidor = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

servidor.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

servidor.bind(("0.0.0.0", 80))

servidor.listen(3)

print("Servidor web iniciado")
print("http://" + wlan.ifconfig()[0])

# ==========================================
# ATENCION DE SOLICITUDES HTTP
# ==========================================

while True:

    cliente, direccion = servidor.accept()

    try:

        cliente.settimeout(3)

        peticion = cliente.recv(2048).decode()

        if not peticion:
            continue

        primera_linea = peticion.split("\r\n")[0]

        # Encender relevador

        if primera_linea.startswith("POST /on "):

            relevador.value(ON)

            print("Relevador encendido")

        # Apagar relevador

        elif primera_linea.startswith("POST /off "):

            relevador.value(OFF)

            print("Relevador apagado")

        # Redireccionar a la pagina principal

        if primera_linea.startswith(
            ("POST /on ", "POST /off ")
        ):

            cliente.sendall(
                b"HTTP/1.1 303 See Other\r\n"
                b"Location: /\r\n"
                b"Connection: close\r\n\r\n"
            )

        else:

            respuesta = pagina_web().encode("utf-8")

            cabecera = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html; charset=UTF-8\r\n"
                "Cache-Control: no-store\r\n"
                "Content-Length: " +
                str(len(respuesta)) + "\r\n"
                "Connection: close\r\n\r\n"
            )

            cliente.sendall(cabecera.encode())

            cliente.sendall(respuesta)

    except Exception as error:

        print("Error del servidor:", error)

    finally:

        cliente.close()


