`timescale 1ns / 1ps
//////////////////////////////////////////////////////////////////////////////////
// Company: 
// Engineer: 
// 
// Create Date: 06.10.2026 21:25:19
// Design Name: 
// Module Name: Decodificador_digita_3a8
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

module decoder3a8(o7, o6, o5, o4, o3, o2, o1, o0, s2, s1, s0, en);
output reg o7, o6, o5, o4, o3, o2, o1, o0;
input s2, s1, s0;
input en;

always @(*) begin
    if (en == 1'b1) begin
        case ({s2, s1, s0})
            3'b000: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b00000001;
            3'b001: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b00000010;
            3'b010: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b00000100;
            3'b011: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b00001000;
            3'b100: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b00010000;
            3'b101: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b00100000;
            3'b110: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b01000000;
            3'b111: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b10000000;
            default: {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b00000000;
        endcase
    end else begin
        {o7,o6,o5,o4,o3,o2,o1,o0} = 8'b00000000;
    end
end
endmodule
