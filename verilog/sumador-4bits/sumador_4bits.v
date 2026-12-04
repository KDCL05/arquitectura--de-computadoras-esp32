`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 22.09.2026 13:35:49
// Design Name: 
// Module Name: sumador_4bits
// Project Name: 
// Target Devices: 
// Tool Versions: 
// Description: 
// 
// Dependencies: 
// 
// Revision:
// Revision 0.01 - File Created
// Additional Comments:
// 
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

    assign S0 = resultado[0];
    assign S1 = resultado[1];
    assign S2 = resultado[2];
    assign S3 = resultado[3];
    assign Cout = resultado[4];
endmodule
