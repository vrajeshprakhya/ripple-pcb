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
u1[5] += NC   # IN- (unused for single-ended PWM)

# Output connection: Driver OUTH -> Gate Resistor -> GATE net
# Pin 2 is OUTH, Pin 3 is OUTL
u1[2] += R_0805(value="10")(1) # Driver OUTH to Resistor pin 1
# The resistor instance created above is anonymous, let's name it for clarity
# Re-instantiating for better readability
rg = R_0805(value="10")
u1[2] += rg[1]
rg[2] += gate

u1[3] += NC   # OUTL unused

# Decoupling capacitor for the IC
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
