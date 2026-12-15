from skidl import *

# Define nets
pwm = Net("PWM")
vcc = Net("VCC")
gate = Net("GATE")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Gate Driver
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

# Power and Ground connections
u1[1] += vcc  # VDD
u1[4] += gnd  # GND

# Input connection
u1[6] += pwm  # IN+
u1[5] += NC    # IN- (unused)

# Output connection
# Pin 2 is OUTH, Pin 3 is OUTL. Using OUTH for the gate signal.
u1[3] += NC    # OUTL (unused)

# Gate resistor to prevent ringing
r_gate = R_0805(value="47")
u1[2] += r_gate[1]
r_gate[2] += gate

# Decoupling capacitor for the IC
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
