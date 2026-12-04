from mfrc522 import MFRC522
from machine import Pin, SPI

spi = SPI(2, baudrate=2500000, polarity=0, phase=0, sck=Pin(18), mosi=Pin(23), miso=Pin(19))
led=Pin(2,Pin.OUT)
spi.init()
rdr=MFRC522(spi=spi, gpioRst=4, gpioCs=5)
print('-------------------------------------------------------------------------')
print ("Colocar credencial para identificar")
print('-------------------------------------------------------------------------\n')

while True:    
    (stat, tag_tipo) = rdr.request(rdr.REQIDL) # funcion REQIDL permite guardar en las variables stat, tag_tipo
    if stat == rdr.OK:
        (stat, raw_uid) = rdr.anticoll()  #función p/buscar o leer y guardar en raw_uid
        if stat == rdr.OK:
           cred_id = "uid --> 0x%02x%02x%02x%02x" %(raw_uid[0], raw_uid[1], raw_uid[2], raw_uid[3])
                         # 0x%02x%02x%02x%02x establecer longitud del dato capturado
           #print(cred_id)
           
           print('Dispositivo identificado con', cred_id, '\n')
           '''
           if '0x00000000' in cred_id:
               led.on()
               print('acceso permitido')
           else:
               led.off()
               print('acceso denegado')
               '''
           