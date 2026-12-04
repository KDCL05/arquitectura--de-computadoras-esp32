`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Module Name: sumador_4bits
// Corrección mínima del original entregado en clase:
//   Las salidas se declaraban en minúscula (s0-s3, cout) pero se asignaban
//   en mayúscula (S0-S3, Cout). Verilog distingue mayúsculas de minúsculas,
//   así que las salidas reales quedaban sin conectar y las asignaciones
//   creaban redes nuevas sin uso. Aquí las asignaciones usan minúscula.
//   No cambia la lógica: resultado = A + B + Cin, de 5 bits.
//   Archivo original sin tocar en verilog/sumador-4bits/sumador_4bits.v
//////////////////////////////////////////////////////////////////////////////////

module sumador_4bits(
    input a1,
    input a2,
    input a3,
    input a0,

    input  wire b3,
    input  wire b2,
    input  wire b1,
    input  wire b0,

    input Cin,

    output s1,
    output s2,
    output s3,
    output s0,
    output cout
    );
    wire [3:0] A;
    wire [3:0] B;
    wire [4:0] resultado;

    assign A = {a3, a2, a1, a0};
    assign B = {b3, b2, b1, b0};

    assign resultado = A + B + Cin;

    assign s0 = resultado[0];
    assign s1 = resultado[1];
    assign s2 = resultado[2];
    assign s3 = resultado[3];
    assign cout = resultado[4];
endmodule
