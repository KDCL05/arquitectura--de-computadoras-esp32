from machine import Pin
import network
import socket

# Credenciales WiFi saneadas: antes estaban escritas en claro en este archivo.
# Ahora se leen de config.py (no versionado). Copia config.example.py
# como config.py en la raiz del ESP32 y pon ahi tus datos.
try:
    from config import WIFI_SSID, WIFI_PASSWORD
except ImportError:
    WIFI_SSID = "TU_SSID"
    WIFI_PASSWORD = "TU_CONTRASENA"

lab = Pin(19,Pin.OUT)
aula = Pin(2,Pin.OUT)

# CONFIGURACIÓN DE RED (WIFI)
ssid = WIFI_SSID
password = WIFI_PASSWORD

wlan = network.WLAN(network.STA_IF) # configura el módulo network en ESP32
if wlan.isconnected() == False:
  print('conectando a red...')
  wlan.active(True)
 
  wlan.connect(ssid,password)  # activa la conexión a una red local
  while wlan.isconnected() == False:
    pass
print('red config:', wlan.ifconfig())

#socket proporciona acceso a la comunicación en red
tcp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # proporciona acceso 
tcp_socket.bind(('',80)) # habilita un punto de conexión (puerto 80)
tcp_socket.listen(8)     # escucha la conexion entrante y se comunica 

def pagina_web(): 
    pagina_html = """
        <html>
            <head>
                <title>Control Web - UdeG</title>
                <meta http-equiv="Content-Type" content="text/html;charset=UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1">
                <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css">
                <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
                <style>
                    body { font-family: 'Poppins', sans-serif; background: #e9ecef; min-height: 100vh; display: flex; align-items: center; margin: 0; }
                    .main-card { border: none; border-radius: 25px; box-shadow: 0 15px 35px rgba(0,0,0,0.2); background: #ffffff; overflow: hidden; width: 100%; }
                    .navbar-udg { background: #00235b; color: #e8b11c; font-weight: 600; padding: 15px; text-align: center; border-bottom: 3px solid #e8b11c; }
                    .logo-container { padding: 0; text-align: center; background: #000; }
                    .logo-udg { width: 100%; height: auto; display: block; }
                    .control-section { padding: 25px 30px; }
                    .actuator-label { font-size: 0.8rem; color: #6c757d; font-weight: 600; text-transform: uppercase; margin-bottom: 15px; }
                    .btn-custom { border-radius: 12px; padding: 12px; font-weight: 600; font-size: 0.9rem; transition: all 0.2s; margin-bottom: 10px; width: 100%; display: block; text-decoration: none; border: none; }
                    .btn-on { background-color: #28a745; color: white; }
                    .btn-off { background-color: #dc3545; color: white; }
                    .btn-custom:active { transform: scale(0.95); }
                    .footer-udg { background: #00235b; color: white; font-size: 0.8rem; padding: 12px; font-weight: 600; text-align: center; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="row justify-content-center">
                        <div class="col-11 col-md-5 col-lg-4">
                            <div class="main-card">
                                <div class="navbar-udg text-uppercase">Web Server</div>
                                
                                <div class="logo-container">
                                    <img src="https://tvazteca.brightspotcdn.com/dims4/default/00c11fe/2147483647/strip/true/crop/830x436+1+0/resize/1200x630!/quality/90/?url=https%3A%2F%2Ftvazteca.brightspotcdn.com%2Fb0%2F5c%2F53d7b53828093ec3f4cc6a232021%2F0" 
                                         class="logo-udg" alt="Leon UdeG">
                                </div>

                                <div class="control-section text-center">
                                    <h5 class="mb-4" style="color: #00235b; font-weight: 600;">Panel de Control WiFi</h5>
                                    <div class="row">
                                        <div class="col-6">
                                            <p class="actuator-label">Laboratorio</p>
                                            <a href="/lab=on" class="btn btn-custom btn-on shadow-sm">ON</a>
                                            <a href="/lab=off" class="btn btn-custom btn-off shadow-sm">OFF</a>
                                        </div>
                                        <div class="col-6">
                                            <p class="actuator-label">Aula</p>
                                            <a href="/aula=on" class="btn btn-custom btn-on shadow-sm">ON</a>
                                            <a href="/aula=off" class="btn btn-custom btn-off shadow-sm">OFF</a>
                                        </div>
                                    </div>
                                </div>
                                <div class="footer-udg small">CUCEI - UNIVERSIDAD DE GUADALAJARA</div>
                            </div>          
                        </div>                                
                    </div>
                </div>
            </body>
        </html>"""  
    return pagina_html

while True:
    # Socket aceptado()    
    conn, addr = tcp_socket.accept()
    print('Nueva conexion desde:  %s' % str(addr))
    
    # Socket recibe()
    request=conn.recv(1024)   #conecta y recibe hasta 1024 bytes (datos)  
    print("")
    print("")
    print("Content %s" % str(request))

    # Socket envia()
    request = str(request)  # la petición HTTP devuelve <<b'GET / + cadena>>
                            
    if request.find('/lab=on') == 6:  # en el índice 6 inicia la / 
        print('Laboratorio ON')
        lab.value(1)
    if request.find('/lab=off') == 6:
        print('Laboratorio OFF')
        lab.value(0)
    if request.find('/aula=on') == 6:
        print('Aula ON')
        aula.value(1)
    if request.find('/aula=off') == 6:
        print('Aula OFF')
        aula.value(0)
        
    response = pagina_web()
    conn.send('HTTP/1.1 200 OK\n')
    conn.send('Content-Type: text/html\n')
    conn.send('Connection: close\n\n')
    conn.sendall(response)
    conn.close()  # cerrar socket()