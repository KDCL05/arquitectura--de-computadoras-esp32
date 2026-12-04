from mfrc522 import MFRC522
from machine import Pin, SPI, I2C
from i2c_lcd import I2cLcd

# UID autorizado saneado: antes estaba escrito en claro en este archivo.
# Ahora se lee de config.py (no versionado). Copia config.example.py
# como config.py y pon ahi el UID de tu tarjeta.
try:
    from config import AUTHORIZED_UID
except ImportError:
    AUTHORIZED_UID = "0x00000000"

i2c=I2C(sda=Pin(21), scl=Pin(22))
spi = SPI(2, baudrate=2500000, polarity=0, phase=0, sck=Pin(18), mosi=Pin(23), miso=Pin(19))
led=Pin(2,Pin.OUT)
lcd=I2cLcd(i2c,0x27,2,16)

# from machine import SoftSPI
# spi =SoftSPI(baudrate=100000, polarity=0, phase=0, sck=Pin(18), mosi=Pin(23), miso=Pin(19))
spi.init()
rdr=MFRC522(spi=spi, gpioRst=4, gpioCs=5)
print('--------------------------------------------')
print ("Leer credencial")
print('--------------------------------------------\n')
lcd.clear()
lcd.putstr('Leer credencial')

while True:      
    (status, etiqueta_tipo) = rdr.request(rdr.REQIDL) # REQIDL guarda en las variables status y etiqueta_tipo
    if status == rdr.OK:
        (status, raw_uid) = rdr.anticoll()  #función para busqueda o lectura, guarda en raw_uid
        if status == rdr.OK:
           cred_id = "valor uid --> 0x%02x%02x%02x%02x" %(raw_uid[0], raw_uid[1], raw_uid[2], raw_uid[3])
                          #0x%02x%02x%02x%02x establece la longitud del dato capturado
           print(cred_id)
           if AUTHORIZED_UID in cred_id:
               led.on()
               lcd.clear()
               lcd.putstr('ACCESO PERMITIDO')  # lcd.putstr despliega en LCD
               print('ACCESO --> PERMITIDO \n')
           else:
               led.off()
               lcd.clear()
               lcd.putstr('ACCESO DENEGADO')
               print('ACCESO --> DENEGADO \n')
           