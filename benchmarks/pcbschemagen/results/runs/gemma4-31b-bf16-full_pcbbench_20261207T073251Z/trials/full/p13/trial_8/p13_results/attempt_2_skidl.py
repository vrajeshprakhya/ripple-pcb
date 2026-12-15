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
u1[1] += vcc  # VDD
u1[4] += gnd  # GND

# Input connection
u1[6] += pwm  # IN+
u1[5] += NC   # IN-

# Output connection: Driver OUTH -> Gate Resistor -> GATE net
rg = R_0805(value="10")
u1[2] += rg[1]
rg[2] += gate

# Mark unused output pin as NC
u1[3] += NC   # OUTL

# Decoupling capacitor for the IC (100nF between VDD and GND)
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
