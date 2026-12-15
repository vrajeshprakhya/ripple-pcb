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

# Power and Ground
u1[1] += vcc    # VDD
u1[4] += gnd    # GND

# Input Signal
u1[6] += pwm    # IN+
u1[5] += NC     # IN- (Unused)

# Output Signal
# OUTL (pin 3) is unused for low-side single output
u1[3] += NC     

# Gate Resistor to limit current and dampen ringing
r_gate = R_0805(value="10")
u1[2] += r_gate[1]  # OUTH -> Resistor
r_gate[2] += gate   # Resistor -> GATE node

# Decoupling capacitor for the IC
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
