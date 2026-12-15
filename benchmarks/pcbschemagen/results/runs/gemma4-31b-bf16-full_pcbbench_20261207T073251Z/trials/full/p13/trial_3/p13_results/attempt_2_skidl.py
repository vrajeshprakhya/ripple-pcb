from skidl import *

# Define nets
vcc = Net("VCC")
pwm = Net("PWM")
gate = Net("GATE")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Gate Driver
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

# Power and Ground
u1[1] += vcc    # VDD
u1[4] += gnd    # GND

# Decoupling Capacitor (Mandatory 100nF)
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

# Input Logic
u1[6] += pwm    # IN+
u1[5] += gnd    # IN- (Tie to GND for single-ended PWM)

# Output Path
# Driver OUTH -> Gate Resistor -> GATE net
r_gate = R_0805(value="10") 
u1[2] += r_gate[1]
r_gate[2] += gate

# Pull-down resistor to ensure GATE is low when inactive
r_pulldown = R_0805(value="100k")
r_pulldown[1] += gate
r_pulldown[2] += gnd

# Mark unused pins as NC to satisfy ERC
u1[3] += NC     # OUTL is unused in this low-side configuration

ERC()
