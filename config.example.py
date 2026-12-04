# Configuración (ejemplo)

# Copia este archivo como `config.py` en la raíz del ESP32 y pon tus datos.
# `config.py` NO se sube a GitHub (está en `.gitignore`).

WIFI_SSID = "TU_SSID"
WIFI_PASSWORD = "TU_CONTRASENA"

# UID de la tarjeta RFID autorizada, tal como lo imprime el lector
# (formato 0x + 8 dígitos hexadecimales). Sin el UID real, el acceso queda denegado.
AUTHORIZED_UID = "0x00000000"
