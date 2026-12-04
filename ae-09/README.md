# AE-09 — Enlace público con ngrok (proyecto integrador)

`main.py` es el código completo del proyecto integrador: ESP32 con MicroPython,
servidor web propio en el puerto 80, sensor de distancia VL53L0X por I2C
(SCL pin 22, SDA pin 21), sensor DHT11 en pin 4 (temperatura y humedad) y
relevador en pin 2 (lógica invertida), controlado desde la web con `/on` y
`/off`. El dashboard se actualiza cada 3 segundos.

Las credenciales WiFi de este archivo ya eran placeholders
(`NOMBRE_WIFI` / `CONTRASENA_WIFI`), no credenciales reales.

Ngrok no está en el código: es un paso externo para exponer el puerto 80 con
un túnel público (`ngrok http <IP-del-ESP32>:80`).

Limitación conocida: este código no incluye botón físico de paro de
emergencia, aunque la consigna del integrador lo exige.

El reporte final está en `docs/integrador/reporte-final.pdf` y la captura del
dashboard en `docs/integrador/evidencia-dashboard.png`.
