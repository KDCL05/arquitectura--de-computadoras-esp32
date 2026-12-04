# Arquitectura de Computadoras — I5629

**Universidad de Guadalajara (UDG), CUCEI — Ingeniería Informática, ciclo 2026B**
**Autor: Kevin David Cuevas Longoria — Trabajo individual**
**Profesor: Roberto Patiño Ruiz**

Repositorio de las actividades de Arquitectura de Computadoras (I5629) a partir de la
AE-06 en adelante, incluido el proyecto integrador con ESP32 y WiFi.

> Nota de privacidad: en los reportes PDF solo se usa el nombre del autor.
> Los códigos de estudiante de la UDG que aparecían en las portadas fueron
> redactados antes de publicarlos, y las credenciales WiFi y el UID RFID que
> estaban escritos en claro en el código fueron reemplazados por `config.py`
> (ver abajo). Nunca se suben credenciales reales a este repositorio.

## Proyecto integrador

Aplicación con ESP32 y WiFi para monitoreo y control inalámbrico.

Un ESP32-WROOM-32 con MicroPython aloja un servidor web (puerto 80) que muestra
en tiempo real la distancia medida con un VL53L0X y la temperatura y humedad de
un DHT11, y permite encender y apagar un relevador desde el navegador
(`ae-09/main.py`, código de la AE-09).

El acceso remoto se hace con un túnel ngrok hacia el puerto 80. Ngrok es una
herramienta externa: no forma parte del código y no hay ninguna llamada ni
configuración de ngrok dentro de `main.py`.

El reporte final del integrador está en `docs/integrador/reporte-final.pdf`
y la captura del dashboard en funcionamiento en
`docs/integrador/evidencia-dashboard.png`.

## Actividades incluidas (AE-06 en adelante)

| Apartado | Actividad | Contenido |
|---|---|---|
| `ae-06/` | AE-06 — Medición de distancia con VL53L0X | `sensor_por_wifi.py`: distancia VL53L0X publicada en un servidor web (puerto 80) |
| `ae-07/` | AE-07 | Pendiente: no se encontró archivo de la AE-07 en Drive |
| `ae-08/` | AE-08 — Servidores web embebidos (nodos IoT) | `control_por_wifi.py`: control web de dos salidas (GPIO 19 y GPIO 2) |
| `ae-09/` | AE-09 — Enlace público con ngrok | `main.py`: integrador completo (VL53L0X + DHT11 + relevador + web) |
| `ae-12/` | AE-12 — Control de acceso con RFID | `acceso_rfid.py`, `identifica_uid.py`: MFRC522 + LCD I2C |
| `src/practicas/gps.py` | Práctica GPS | Código extraído de la sección 5 de `docs/practicas/reporte-gps.pdf` (no existía como `.py` independiente en Drive) |
| `verilog/` | Electrónica digital en Verilog (Vivado) | Decodificador 3 a 8 y sumador de 4 bits (solo los `.v`, sin los proyectos Vivado completos) |
| `docs/` | Reportes | Reportes del integrador, de las prácticas (GPS, memoria y E/S del ESP32, DHT + GY-906) y de Verilog |

No se incluyen las actividades AE-01 a AE-05, las consignas del docente, las
diapositivas del curso ni las librerías de terceros como archivo ZIP. Las
dependencias reales están listadas abajo.

## Hardware usado

- ESP32-WROOM-32 con MicroPython (v1.29.0), programado con Thonny
- Sensores: VL53L0X (distancia, I2C), DHT11/DHT22 (temperatura y humedad),
  GY-906 / MLX90614 (temperatura infrarroja), GPS GY-GPSMV2 (u-blox NEO-6M,
  UART2, 9600 baudios, tramas NMEA 0183)
- MFRC522 (RFID), LCD 16×2 I2C, OLED SSD1306, relevador, LED, protoboard
- Verilog en Vivado: decodificador 3 a 8 con enable, sumador de 4 bits y
  multiplexor 4 a 1 (el `.v` del multiplexor está pendiente, ver abajo)

## Cómo correr el código

1. Instala MicroPython en el ESP32 con Thonny.
2. Copia las librerías necesarias al ESP32 (`vl53l0x`, `ssd1306`, `mfrc522`,
   `i2c_lcd`, `micropyGPS`; `mlx90614.py` está en `lib/`).
3. Copia `config.example.py` como `config.py` y pon ahí tu SSID, tu
   contraseña WiFi y el UID RFID autorizado. `config.py` **no** se sube a
   GitHub (está en `.gitignore`).
4. Copia el archivo de la actividad que quieras probar como `main.py` en el
   ESP32 y reinícialo. Para el integrador usa `ae-09/main.py`.
5. Abre en el navegador la IP que muestra el ESP32, puerto 80.
6. Opcional, para acceso remoto: `ngrok http <IP-del-ESP32>:80`.

## Problemas reales encontrados

Documentados en la sección 6 del reporte final (`docs/integrador/reporte-final.pdf`):

- Brownout del ESP32 por alimentación.
- Error I2C `ENODEV` al inicializar el VL53L0X (dispositivo no detectado).
- Incompatibilidad de versiones de la librería VL53L0X y lecturas erróneas,
  resueltas con manejo de excepciones y valor de error.
- Timeout `ETIMEDOUT` y lecturas DHT incorrectas.

## Limitaciones conocidas

- El código de la AE-09 **no incluye un botón físico de paro de emergencia**,
  aunque la consigna del integrador lo exige. Tampoco hay configuración de
  ngrok dentro del código: es un paso externo.
- El dashboard no tiene autenticación (el propio reporte final lo señala
  como mejora).
- No hay almacenamiento histórico de mediciones ni MQTT/WebSockets.
- `verilog/sumador-4bits/sumador_4bits.v` se publica tal cual se entregó,
  sin corregir: sus salidas se declaran en minúscula (`s0`–`s3`, `cout`)
  pero se asignan en mayúscula (`S0`–`S3`, `Cout`), y Verilog distingue
  mayúsculas de minúsculas, por lo que conviene revisarlo antes de
  presentarlo como funcional.
- El código GPS solo existía dentro del reporte; `src/practicas/gps.py` se
  generó a partir de ese código, sin cambios de lógica.

## Pendientes

- `verilog/multiplexor-4a1/` — el archivo `.v` del multiplexor está en la PC
  de Kevin; se agregará cuando lo suba.
- `src/practicas/gps.py` — ya incluido (extraído del reporte); el archivo
  `.py` original, si existe en la PC, lo reemplazará cuando se suba.
- `ae-07/` — sin archivo en Drive; pendiente de confirmar su contenido.

## Estructura

```
arquitectura-de-computadoras-esp32/
├── README.md
├── .gitignore
├── config.example.py
├── ae-06/                  # AE-06: VL53L0X por WiFi
├── ae-07/                  # AE-07: pendiente
├── ae-08/                  # AE-08: servidores web embebidos
├── ae-09/                  # AE-09: integrador (VL53L0X + DHT11 + relevador)
├── ae-12/                  # AE-12: control de acceso RFID
├── src/practicas/          # gps.py (extraído del reporte GPS)
├── lib/                    # mlx90614.py (driver de terceros)
├── verilog/
│   ├── decodificador-3a8/
│   └── sumador-4bits/
└── docs/
    ├── integrador/         # reporte final y evidencia del dashboard
    ├── practicas/          # GPS, memoria y E/S, DHT + GY-906
    └── verilog/            # reportes decodificador y multiplexor
```
