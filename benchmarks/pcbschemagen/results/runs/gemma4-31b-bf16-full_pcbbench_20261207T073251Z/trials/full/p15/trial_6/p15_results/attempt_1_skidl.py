from skidl import *

# Define Power and Signal Nets
pwm = Net("PWM")
vcc1 = Net("VCC1")
vcc2 = Net("VCC2")
vee2 = Net("VEE2")
out_node = Net("OUT")

# Define Isolated Ground Domains
gnd1 = Net("GND1")
gnd2 = Net("GND2")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Isolated Gate Driver
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")

# Primary Side Connections
u1[1] += vcc1      # VCC1
u1[2] += pwm       # IN+
u1[3] += gnd1      # IN- (Tie to GND for single-ended input)
u1[4] += gnd1      # GND1

# Secondary Side Connections
u1[5] += vcc2      # VCC2 (+15V)
u1[7] += gnd2      # GND2 (Reference)
u1[8] += vee2      # VEE2 (-9V)

# Output Connection with Gate Resistor
r_gate = R_0805(value="10")
u1[6] += r_gate[1] # Driver OUT -> Resistor
r_gate[2] += out_node

# Decoupling Capacitors
# Primary side decoupling
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vcc1
c_dec1[2] += gnd1

# Secondary side decoupling (VCC2)
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vcc2
c_dec2[2] += gnd2

# Secondary side decoupling (VEE2)
c_dec3 = C_0805(value="100nF")
c_dec3[1] += vee2
c_dec3[2] += gnd2

ERC()
