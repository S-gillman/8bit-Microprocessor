import sys

"""
Only for opcode:
For all operations(8bit):
    (0000),(0000)
    (SUB,(3AFS)),((2RS),DWE,WE)

    Sub works to both substract or display the vaules as a number. 
    If subtract is initialized as true,
    the display will show a number; else, the display will show a letter. 
    The ouptut of the operation does not need to be used as a display and thus the 
    subtract can be used for both funcitons.
    
    For AFS (b'3bit) ALU Funciton Select:
    NOP:0
    AND:1
    OR:2
    XOR:3
    ADD:4
    SHL:5 
    SHR:6
    //NOP:7

    For RSS (b'2bit) Register Select:
    ROMData:0
    ALU:1
    DataA:2
    //None:3
    """
# Operation hex adress in PROM
op = {
"NOP": "0", #none
"LDR": "1", #Loadregister
"MOV": "2", #Move
"AND": "3", #And
"OR":  "4", #Or
"XOR": "5", #Xor
"ADD": "6", #Addition
"SUB": "7", #Subtraction
"SHL": "8", #Shift Left
"SHR": "9", #Shift Right
"DISP":"a", #Display int
"WRT": "b", #Display char
}

"""
24 bit PROM values:
D: b'8 Datain or | -> Both of these for LSB: DDDD DDDD or 0000 BBBB
B: b'4 RadrB     | 

A: b'4 RadrA
W: b'4 Wadr
P: b'8 Opadr (only uses 4 bits for now)

So it's:
0000 PPPP, 0WWW 0AAA DDDD DDDD for no operation or moving
0000 PPPP, 0WWW 0AAA 0000 0BBB for operations (nAdr, fromA, 000, fromB)

Formatting:
MOV R#, R#2
"""

# main(sys.argv)
def main(args):
    try:
        #PPWADD
        #PPWAfB
        fill="0000"
        with open(args[1], "r") as file, open(args[2], "w") as nfile:
            lines = file.readlines()
            if (not lines): return
            for line in lines:
                line=line.strip()
                if not line or line.startswith("#") or line.strip().startswith("#"): 
                    continue
                parts = line.split(maxsplit=1)
                if parts[0] not in op:
                    print(f"Skipping invalid instruction or malformed comment: {parts[0]}")
                    continue
                operation = op[parts[0]]
                match operation:
                    case "0"|"c": #
                        nfile.write(f"{int(operation, 16):024b}\n")
                    case "1": #WD
                        subparts = [item.strip().replace("R", "") for item in parts[1].split(",")]
                        binary = f"{int(operation, 16):08b}{int(subparts[0], 10):04b}{fill}{int(subparts[1], 10):08b}\n"
                    case "3"|"4"|"5"|"6"|"7": #WAB
                        subparts = [item.strip().replace("R", "") for item in parts[1].split(",")]
                        binary = f"{int(operation, 16):08b}{int(subparts[0], 10):04b}{int(subparts[1], 10):04b}{fill}{int(subparts[2], 10):04b}\n"
                    case "2"|"8"|"9": #WA
                        subparts = [item.strip().replace("R", "") for item in parts[1].split(",")]
                        binary = f"{int(operation, 16):08b}{int(subparts[0], 10):04b}{int(subparts[1], 10):04b}{fill}{fill}\n"
                    case "a"|"b":#A
                        subparts = [item.strip().replace("R", "") for item in parts[1].split(",")]
                        binary = f"{int(operation, 16):08b}{fill}{int(subparts[0], 10):04b}{fill}{fill}\n"
                hexadecimal = f"{int(binary, 2):06x}"
                nfile.write(f"{hexadecimal}\n")

    except (FileNotFoundError, IndexError):
        print("Error: Wrong file, nerd.")
        return
if __name__ == "__main__":
    main(["compiler.py", "FakeAssembly.txt", "Hexadecimal.txt"])