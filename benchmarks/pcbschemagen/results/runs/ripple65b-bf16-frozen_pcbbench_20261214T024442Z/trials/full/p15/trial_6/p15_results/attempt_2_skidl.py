from skidl import *

# Define nets
PWM  = Net("PWM")
VCC1 = Net("VCC1")
VCC2 = Net("VCC2")
VEE2 = Net("VEE2")
OUT  = Net("OUT")
GND1 = Net("GND1")
GND2 = Net("GND2")

# Gate resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate = R_0805(value="1k")

# Decoupling capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated gate driver
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u1[1] += VCC1          # VCC1
u1[2] += PWM           # IN+
u1[3] += GND1          # IN-
u1[4] += GND1          # GND1
u1[5] += VCC2          # VCC2
u1[6] += r_gate[1]     # OUT -> gate resistor
u1[7] += GND2          # GND2
u1[8] += VEE2          # VEE2

# Gate resistor to output node
r_gate[2] += OUT

# Decoupling capacitors
c1 = C_0805(value="100nF")
c1[1] += VCC1
c1[2] += GND1

c2 = C_0805(value="100nF")
c2[1] += VCC2
c2[2] += GND2

c3 = C_0805(value="100nF")
c3[1] += VEE2
c3[2] += GND2

ERC()
