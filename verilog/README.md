# Verilog (Vivado)

Solo se incluyen los archivos fuente `.v`; no se suben los proyectos Vivado
completos (`.cache/`, `.runs/`, `.hw/`).

- `decodificador-3a8/Decodificador_digita_3a8.v`: decodificador binario 3 a 8
  con señal de enable. Reporte en `docs/verilog/reporte-decodificador-3a8.pdf`.
- `sumador-4bits/sumador_4bits.v`: sumador de 4 bits. Corregido el
  2026-12-04: las asignaciones de salida pasaron de mayúscula (`S0`–`S3`,
  `Cout`) a minúscula (`s0`–`s3`, `cout`), sin cambios de lógica.
  Pendiente compilarlo en Vivado antes de presentarlo como funcional.
