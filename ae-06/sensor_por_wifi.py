from machine import Pin, I2C
import network
import socket
from vl53l0x import VL53L0X

# Credenciales WiFi saneadas: antes estaban escritas en claro en este archivo.
# Ahora se leen de config.py (no versionado). Copia config.example.py
# como config.py en la raiz del ESP32 y pon ahi tus datos.
try:
    from config import WIFI_SSID, WIFI_PASSWORD
except ImportError:
    WIFI_SSID = "TU_SSID"
    WIFI_PASSWORD = "TU_CONTRASENA"

# CONFIGURACIÓN DE HARDWARE (I2C Y SENSOR)
# ==========================================
i2c = I2C(0, sda=Pin(21), scl=Pin(22), freq=400000) # 400kHz para lectura más rápida

try:
    laser = VL53L0X(i2c)
    laser.set_measurement_timing_budget(33000) # 33ms por medición
    laser.start() 
    sensor_ok = True
    print("VL53L0X: Modo continuo activado")
except Exception as e:
    sensor_ok = False
    print("Error al iniciar el sensor:", e)
ssid = WIFI_SSID
password = WIFI_PASSWORD

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

while not wlan.isconnected():
    pass
print('Conectado a:', ssid)
print('IP de acceso:', wlan.ifconfig()[0])

# ==========================================
# 3. DISEÑO DE LA PÁGINA WEB (SIN META REFRESH)
# ==========================================
def pagina_web():
    return """
    <html>
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <link rel="stylesheet" href="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css">
            <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
            <style>
                body { font-family: 'Poppins', sans-serif; background: #f0f2f5; min-height: 100vh; display: flex; align-items: center; margin: 0; }
                .main-card { border: none; border-radius: 25px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); background: #ffffff; overflow: hidden; width: 100%; max-width: 400px; margin: auto; }
                .navbar-udg { background: #00235b; color: #e8b11c; font-weight: 600; padding: 15px; text-align: center; border-bottom: 3px solid #e8b11c; }
                .logo-container { padding: 0; background: #000; }
                .logo-udg { width: 100%; height: auto; display: block; }
                .monitor-section { padding: 30px; text-align: center; }
                .dist-circle { 
                    width: 160px; height: 160px; border-radius: 50%; 
                    border: 10px solid #dc3545; margin: 20px auto;
                    display: flex; align-items: center; justify-content: center;
                    flex-direction: column; transition: border-color 0.2s;
                }
                .dist-value { font-size: 1.8rem; font-weight: 600; color: #333; }
                .dist-label { font-size: 0.7rem; text-transform: uppercase; color: #999; letter-spacing: 1px; margin-bottom: -5px; }
                .footer-udg { background: #00235b; color: white; font-size: 0.75rem; padding: 12px; text-align: center; font-weight: 400; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="main-card">
                    <div class="navbar-udg">Web server</div>
                    <div class="logo-container">
                        <img src="https://tvazteca.brightspotcdn.com/dims4/default/00c11fe/2147483647/strip/true/crop/830x436+1+0/resize/1200x630!/quality/90/?url=https%3A%2F%2Ftvazteca.brightspotcdn.com%2Fb0%2F5c%2F53d7b53828093ec3f4cc6a232021%2F0" class="logo-udg">
                    </div>
                    <div class="monitor-section">
                        <h5 style="color: #00235b; font-weight: 600;">Distancia VL53L0X</h5>
                        <div class="dist-circle" id="circulo">
                            <span class="dist-label">Medición</span>
                            <span class="dist-value" id="valor">---</span>
                        </div>
                        <p class="text-muted small">Lectura en tiempo real</p>
                    </div>
                    <div class="footer-udg">CUCEI - UNIVERSIDAD DE GUADALAJARA</div>
                </div>
            </div>

            <script>
                setInterval(() => {
                    fetch('/datos')
                        .then(res => res.text())
                        .then(data => {
                            let d = parseFloat(data);
                            const valEl = document.getElementById('valor');
                            const cirEl = document.getElementById('circulo');
                            if (d > 0 && d < 800) {
                                valEl.innerText = d.toFixed(1) + ' cm';
                                cirEl.style.borderColor = '#28a745';
                            } else {
                                valEl.innerText = '---';
                                cirEl.style.borderColor = '#dc3545';
                            }
                        });
                }, 200); // Consulta cada 200 milisegundos
            </script>
        </body>
    </html>
    """

# ==========================================
# 4. SERVIDOR SOCKET
# ==========================================
tcp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
tcp_socket.bind(('', 80))
tcp_socket.listen(5)

while True:
    try:
        conn, addr = tcp_socket.accept()
        request = str(conn.recv(1024))
        
        # Si JavaScript pide solo los datos del sensor
        if request.find('GET /datos') != -1:
            lectura_cm = 999
            if sensor_ok:
                try:
                    lectura_cm = laser.read() / 10
                except:
                    pass
            conn.send('HTTP/1.1 200 OK\nContent-Type: text/plain\nConnection: close\n\n')
            conn.sendall(str(lectura_cm))
            
        # Ignorar peticiones automáticas de favicon para no saturar
        elif request.find('GET /favicon.ico') != -1:
            conn.send('HTTP/1.1 404 Not Found\nConnection: close\n\n')
            
        # Carga inicial de la página completa
        else:
            conn.send('HTTP/1.1 200 OK\nContent-Type: text/html\nConnection: close\n\n')
            conn.sendall(pagina_web())
        conn.close()
        
    except Exception as e:
        print("Error en el servidor:", e)