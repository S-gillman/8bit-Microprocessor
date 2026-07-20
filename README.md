# 8bit-Microprocessor
Simple microprocessor with a few baisic commands
# Microprocessor info:
This microprocessor was created in Logisim Evolution v4.0.0.
8bit microprocessor with a 24bit input, 16 registers (0-15) a few baisic binary commands and a seven bit ascii display.
There is no calculated timing delay as it has only been simulated virtually.
Logisim Evolution is needed to open the microprocessor file.
After converting the commands to machine code, it should be copied into the top PROM below the counter.
# Commands
"NOP": "0", #none
"LDR": "1", #Loadregister
"MOV": "2", #Move
"AND": "3", #And
"OR":  "4", #Or
"XOR": "5", #Xor
"ADD": "6", #Addition
"SUB": "7", #Subtraction
"SHL": "8", #Shift Left 1bit
"SHR": "9", #Shift Right 1bit
"DISP":"a", #Display int
"WRT": "b", #Display char
# Command Syntax
The commands are written simmilar to assembly and is as follows:
CMD R1,R2,R3,val
The commands will not use all of these so only write the ones that are necessary:
R1 is the register that the ouput will go to
R2 is input A
R3 is input B
val is a decimal number input
Eg. for the subtraction R1-R0 would be: SUB R3,R1,R0; where R3 is the output location.
Eg. Loading a register with the value 25: LDR R0,25
DISP takes a raw integer value and converts it into the corresponding ASCII number value to display.
WRT takes the raw value from the register and displays it.
# Writing and Transferring code
The code can be written in a text file in the same folder as the program. The text file should be named "FakeAssembly.txt" as for the compiler to recognize the file. The output machine code will be created in another text file called "Hexadecimal.txt".
The compiler will ignore lines that are empty and lines with '#' as to add commentary as needed.
After creating the new "Hexadecimal.txt" file, the values can be copied directly from the file and pasted into the top ROM in the circuit below the counter. This is done by selecting the counter, selecting 'contents' under the properties tab and 'click to edit'.