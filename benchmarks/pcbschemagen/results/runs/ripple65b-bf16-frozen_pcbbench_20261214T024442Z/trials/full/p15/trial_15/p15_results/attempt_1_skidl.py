from skidl import *

# Define nets
PWM = Net("PWM")
VCC1 = Net("VCC1")
VCC2 = Net("VCC2")
VEE2 = Net("VEE2")
GND1 = Net("GND1")
GND2 = Net("GND2")
OUT = Net("OUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# Gate resistor
r1 = R_0805(value="1k")

# Decoupling capacitors
c1 = C_0805(value="100nF")  # u1 primary VCC1-GND1
c2 = C_0805(value="100nF")  # u1 secondary VCC2-GND2
c3 = C_0805(value="100nF")  # u1 secondary VEE2-GND2
c4 = C_0805(value="100nF")  # u2 primary VCC1-GND1
c5 = C_0805(value="100nF")  # u2 secondary VCC2-GND2
c6 = C_0805(value="100nF")  # u2 secondary VEE2-GND2

# Connect UCC5390E (u1)
u1[1] += VCC1   # VCC1
u1[2] += PWM    # IN+
u1[3] += GND1   # IN-
u1[4] += GND1   # GND1
u1[5] += VCC2   # VCC2
u1[6] += r1[1]  # OUT -> gate resistor
u1[7] += GND2   # GND2
u1[8] += VEE2   # VEE2

# Connect isolated DC/DC (u2)
u2[1] += VCC1   # +VIN
u2[2] += GND1   # -VIN
u2[5] += VEE2   # -VOUT
u2[6] += GND2   # 0V
u2[7] += VCC2   # +VOUT

# Gate resistor
r1[2] += OUT

# Decoupling capacitors
c1[1] += VCC1
c1[2] += GND1

c2[1] += VCC2
c2[2] += GND2

c3[1] += VEE2
c3[2] += GND2

c4[1] += VCC1
c4[2] += GND1

c5[1] += VCC2
c5[2] += GND2

c6[1] += VEE2
c6[2] += GND2

ERC()
