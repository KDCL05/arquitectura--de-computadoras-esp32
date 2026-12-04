# AE-06 — Medición de distancia con VL53L0X por WiFi

`sensor_por_wifi.py` mide la distancia con un VL53L0X (I2C, 400 kHz) y la
publica en un servidor web en el puerto 80, con actualización en tiempo real.

Las credenciales WiFi se leen de `config.py` (ver `config.example.py` en la
raíz del repositorio). Antes estaban escritas en claro en este archivo y
fueron reemplazadas.
