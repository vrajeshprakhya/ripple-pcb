from skidl import *

# Define nets
pwm   = Net("PWM")
vcc1  = Net("VCC1")
vcc2  = Net("VCC2")
vee2  = Net("VEE2")
out   = Net("OUT")
gnd1  = Net("GND1")
gnd2  = Net("GND2")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")

# Gate resistor
r_gate = R_0805(value="10")

# Decoupling capacitors
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Connect UCC5390E
u1[1] += vcc1      # VCC1
u1[2] += pwm       # IN+
u1[3] += gnd1      # IN-
u1[4] += gnd1      # GND1
u1[5] += vcc2      # VCC2
u1[6] += r_gate[1] # OUT -> gate resistor
u1[7] += gnd2      # GND2
u1[8] += vee2      # VEE2

# Gate resistor to output
r_gate[2] += out

# Decoupling capacitors
c1[1] += vcc1
c1[2] += gnd1
c2[1] += vcc2
c2[2] += gnd2

ERC()
