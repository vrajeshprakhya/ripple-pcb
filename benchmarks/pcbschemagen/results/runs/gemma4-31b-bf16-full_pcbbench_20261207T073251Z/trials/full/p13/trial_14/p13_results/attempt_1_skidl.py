from skidl import *

# Define nets
vcc = Net("VCC")
pwm = Net("PWM")
gate = Net("GATE")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Gate Driver
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

# Power and Ground
u1[1] += vcc    # VDD
u1[4] += gnd    # GND

# Decoupling capacitor (100nF)
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

# Input Logic
u1[6] += pwm    # IN+
u1[5] += gnd    # IN- tied to GND for single-ended PWM

# Output Path
# UCC27511 pin 2 is OUTH, pin 3 is OUTL. 
# For a low-side driver, we use OUTH to drive the gate high.
u1[3] += NC     # OUTL unused

r_gate = R_0805(value="10") # Gate resistor
u1[2] += r_gate[1]
r_gate[2] += gate

ERC()
