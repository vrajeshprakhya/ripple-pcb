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
u1[1] += vcc    # Pin 1: VDD
u1[4] += gnd    # Pin 4: GND

# Decoupling capacitor (100nF between VDD and GND)
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

# Input connection
u1[6] += pwm    # Pin 6: IN+
u1[5] += NC     # Pin 5: IN- (unused)

# Output connection
# Instantiate gate resistor explicitly to avoid unconnected pin errors
r_gate = R_0805(value="10")
u1[2] += r_gate[1]  # Pin 2: OUTH -> Resistor Terminal 1
r_gate[2] += gate   # Resistor Terminal 2 -> GATE net

# Mark remaining unused pins as NC
u1[3] += NC     # Pin 3: OUTL (unused)

ERC()
