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

# Decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

# Input signals
u1[6] += pwm    # IN+
u1[5] += gnd    # IN- (tied to GND for single-ended PWM)

# Output path: Driver -> Gate Resistor -> GATE net
# Using 1k from the provided E24 list as the gate resistor
r_gate = R_0805(value="1k")
u1[2] += r_gate[1] # OUTH
r_gate[2] += gate

# Pull-down resistor on GATE to ensure it stays low when not driven
r_pulldown = R_0805(value="4.7k")
r_pulldown[1] += gate
r_pulldown[2] += gnd

# Mark unused pins as NC (UCC27511 has pins 1-6, all used)
# Pin 3 (OUTL) is not used in this low-side single-channel config
u1[3] += NC

ERC()
