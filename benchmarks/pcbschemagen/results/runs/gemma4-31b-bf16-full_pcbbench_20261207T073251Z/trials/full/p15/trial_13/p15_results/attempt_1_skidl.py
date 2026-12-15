from skidl import *

# Define Nets
# Primary Side
pwm = Net("PWM")
vcc1 = Net("VCC1")
gnd_pri = Net("GND_PRI")

# Secondary Side
vcc2 = Net("VCC2")
vee2 = Net("VEE2")
gnd_sec = Net("GND_SEC")
out_net = Net("OUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Isolated Gate Driver
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")

# Primary Side Connections
u1[1] += vcc1        # VCC1
u1[2] += pwm         # IN+
u1[3] += gnd_pri     # IN- (tied to GND for single-ended PWM)
u1[4] += gnd_pri     # GND1

# Secondary Side Connections
u1[5] += vcc2        # VCC2
u1[6] += out_net     # OUT
u1[7] += gnd_sec     # GND2
u1[8] += vee2        # VEE2

# Gate Resistor
r_gate = R_0805(value="10")
out_net += r_gate[1]
r_gate[2] += Net("MOSFET_GATE") # Final output to MOSFET

# Decoupling Capacitors
# Primary decoupling
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vcc1
c_dec1[2] += gnd_pri

# Secondary decoupling (Positive rail)
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vcc2
c_dec2[2] += gnd_sec

# Secondary decoupling (Negative rail)
c_dec3 = C_0805(value="100nF")
c_dec3[1] += gnd_sec
c_dec3[2] += vee2

ERC()
