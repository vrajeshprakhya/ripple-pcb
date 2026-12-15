from skidl import *

# Nets
pwm = Net("PWM")
vcc1 = Net("VCC1")
vcc2 = Net("VCC2")
vee2 = Net("VEE2")
out = Net("OUT")
gnd1 = Net("GND1")
gnd2 = Net("GND2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")
u2 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# Gate resistor
r_gate = R_0805(value="10")

# Decoupling capacitors
c1 = C_0805(value="100nF")  # u1 primary
c2 = C_0805(value="100nF")  # u1 secondary VCC2
c3 = C_0805(value="100nF")  # u1 secondary VEE2
c4 = C_0805(value="100nF")  # u2 primary
c5 = C_0805(value="100nF")  # u2 secondary VCC2
c6 = C_0805(value="100nF")  # u2 secondary VEE2

# Connect u2 (isolated DC/DC)
u2[1] += vcc1   # +VIN
u2[2] += gnd1   # -VIN
u2[5] += vee2   # -VOUT
u2[6] += gnd2   # 0V
u2[7] += vcc2   # +VOUT

# Connect u1 (isolated gate driver)
u1[1] += vcc1   # VCC1
u1[2] += pwm    # IN+
u1[3] += gnd1   # IN-
u1[4] += gnd1   # GND1
u1[5] += vcc2   # VCC2
u1[6] += r_gate[1]  # OUT -> gate resistor
u1[7] += gnd2   # GND2
u1[8] += vee2   # VEE2

# Gate resistor to OUT
r_gate[2] += out

# Decoupling connections
c1[1] += vcc1
c1[2] += gnd1

c2[1] += vcc2
c2[2] += gnd2

c3[1] += vee2
c3[2] += gnd2

c4[1] += vcc1
c4[2] += gnd1

c5[1] += vcc2
c5[2] += gnd2

c6[1] += vee2
c6[2] += gnd2

ERC()
