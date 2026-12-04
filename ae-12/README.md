# AE-12 — Control de acceso con RFID

- `acceso_rfid.py`: control de acceso con MFRC522 + LCD I2C. Lee el UID de la
  tarjeta y concede o deniega el acceso. El UID autorizado se lee de
  `config.py` (ver `config.example.py`); antes estaba escrito en claro en
  este archivo y fue reemplazado por un placeholder.
- `identifica_uid.py`: lector mínimo de UID RFID; la comprobación de acceso
  está comentada y su UID fue reemplazado por un placeholder.
