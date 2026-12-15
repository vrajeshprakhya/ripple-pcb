from skidl import *

# Define Nets
vcc = Net("VCC")
gnd = Net("GND")
pwm = Net("PWM")
gate = Net("GATE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Gate Driver
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

# Power and Ground connections
u1[1] += vcc  # VDD
u1[4] += gnd  # GND

# Input connections
u1[6] += pwm  # IN+
u1[5] += gnd  # IN- (Tied to GND for single-ended PWM input)

# Output connection: Driver OUTL -> Gate Resistor -> GATE node
r_gate = R_0805(value="10")
u1[3] += r_gate[1]
r_gate[2] += gate

# Unused pins
u1[2] += NC   # OUTH is not used for low-side driving

# Decoupling capacitor for the IC
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
