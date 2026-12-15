from skidl import *

# Define nets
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
u1[1] += vcc    # VDD
u1[4] += gnd    # GND

# Decoupling capacitor (100nF between VDD and GND)
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

# Input connection
u1[6] += pwm    # IN+
u1[5] += NC     # IN- (unused for single-ended PWM)

# Output connection
# UCC27511 pin 2 is OUTH, pin 3 is OUTL. 
# For a low-side driver, we use OUTH to drive the gate.
u1[2] += R_0805(value="10")[1] # Driver OUTH -> Gate Resistor
# The second pin of the resistor goes to the GATE net
# Since the resistor is created inline, we capture it to connect pin 2
r_gate = R_0805(value="10")
u1[2] += r_gate[1]
r_gate[2] += gate

# Mark unused pins as NC
u1[3] += NC     # OUTL unused

ERC()
