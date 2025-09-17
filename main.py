# Import basic logic gates
from nand import NAND_gate
from not_gate import NOT_gate
from and_gate import AND_gate
from or_gate import OR_gate
from xor_gate import XOR_gate

# ------------------------
# Half-Adder
# ------------------------
def half_adder(a, b):
    s = XOR_gate(a, b)   # sum
    c = AND_gate(a, b)   # carry
    return (s, c)

# ------------------------
# Full-Adder
# ------------------------
def full_adder(a, b, c):
    # First half-adder
    s1, c1 = half_adder(a, b)
    
    # Second half-adder
    s, c2 = half_adder(s1, c)
    
    # Carry-out
    c_out = OR_gate(c1, c2)
    
    return (s, c_out)

# ------------------------
# ALU
# ------------------------
def ALU(a, b, c, opcode):
    if opcode == 0:
        s, carry = half_adder(a, b)
    elif opcode == 1:
        s, carry = full_adder(a, b, c)
    return (s, carry)

# ------------------------
# Test Half-Adder
# ------------------------
print("Half-Adder Tests")
print(f"0 + 0 = {half_adder(0,0)}")  # (0, 0)
print(f"0 + 1 = {half_adder(0,1)}")  # (1, 0)
print(f"1 + 0 = {half_adder(1,0)}")  # (1, 0)
print(f"1 + 1 = {half_adder(1,1)}")  # (0, 1)

# ------------------------
# Test Full-Adder
# ------------------------
print("\nFull-Adder Tests")
print(f"0 + 0 + 0 = {full_adder(0,0,0)}")  # (0, 0)
print(f"0 + 0 + 1 = {full_adder(0,0,1)}")  # (1, 0)
print(f"0 + 1 + 1 = {full_adder(0,1,1)}")  # (0, 1)
print(f"1 + 1 + 1 = {full_adder(1,1,1)}")  # (1, 1)

# ------------------------
# Test ALU
# ------------------------
print("\nALU Tests")
print(f"ALU(0,0,1,0) = {ALU(0,0,1,0)}")  # Half-adder
print(f"ALU(0,0,1,1) = {ALU(0,0,1,1)}")  # Full-adder
print(f"ALU(1,1,1,0) = {ALU(1,1,1,0)}")  # Half-adder
print(f"ALU(1,1,1,1) = {ALU(1,1,1,1)}")  # Full-adder
