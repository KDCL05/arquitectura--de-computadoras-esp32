# Codigo extraido de la seccion 5 del reporte GPS (docs/practicas/reporte-gps.pdf).
# No existia como archivo .py independiente en Drive: este archivo se genero
# a partir del codigo comentado del reporte, sin cambios de logica.
# Actividad GPS - ESP32 + modulo GPS GY-GPSMV2 (u-blox NEO-6M), UART2 (GPIO 16/17, 9600 baudios).
# Libreria requerida en el ESP32: micropyGPS.py

from machine import Pin, UART      # Pin: control de GPIO | UART: puerto serial
from micropyGPS import MicropyGPS  # clase que decodifica las tramas NMEA
import time                        # retardos

# --- Configuracion del puerto serial (UART2 del ESP32) ---
# RX = GPIO16 (recibe lo que transmite el TX del GPS)
# TX = GPIO17 (transmite hacia el RX del GPS)
# El NEO-6M trabaja por defecto a 9600 baudios, 8 bits, sin paridad, 1 stop
uart = UART(2, rx=16, tx=17, baudrate=9600, parity=None, stop=1,
            timeout=5000, rxbuf=1024)

gps = MicropyGPS(local_offset=-6)  # objeto decodificador; hora local = UTC-6
led = Pin(2, Pin.OUT)              # LED integrado (GPIO2) como indicador

def ajustar_trama(trama):
    """Ajusta una trama $GPRMC al formato del decodificador en linea (rl.se):
    1) elimina los campos vacios (comas duplicadas)
    2) sustituye el final por los valores E,A*06"""
    partes = [p for p in trama.split(',') if p != '']
    return ','.join(partes[:-1]) + ',E,A*06'

def a_decimal(coord):
    """Convierte [grados, minutos, hemisferio] a grados decimales con signo"""
    valor = coord[0] + coord[1] / 60
    return -valor if coord[2] in ('S', 'W') else valor

while True:
    buf = uart.readline()          # lee una linea (trama) del GPS en bytes
    if buf is None:                # si no llego nada, vuelve a intentar
        continue

    print(buf)                     # TRAMA CRUDA: es la que se entrega en Classroom

    for byte in buf:               # alimenta el decodificador caracter por caracter
        gps.update(chr(byte))

    try:
        trama = buf.decode().strip()   # bytes -> texto
        if trama[3:6] == 'RMC':        # solo las tramas RMC se ajustan
            print('Trama ajustada:', ajustar_trama(trama))
    except Exception:
        pass                           # trama danada: se ignora

    print('UTC timestamp:', gps.timestamp)
    print('Fecha:', gps.date_string('long'))
    print('Satelites:', gps.satellites_in_use)
    print('Altitud:', gps.altitude)
    print('Latitud:', gps.latitude)
    print('Longitud:', gps.longitude)
    print('Latitud / Longitud decimal:', a_decimal(gps.latitude),
          a_decimal(gps.longitude))
    print('Horizontal dilucion de precision:', gps.hdop)
    print()

    led.value(not led.value())     # parpadeo del LED en cada lectura
    time.sleep(1)
