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
# Pins: 1:VDD, 2:OUTH, 3:OUTL, 4:GND, 5:IN-, 6:IN+
u1 = Part("test", "UCC27511", footprint="test:UCC27511")

# Power connections
u1[1] += vcc
u1[4] += gnd

# Input connections
u1[6] += pwm    # IN+ receives the PWM signal
u1[5] += gnd    # IN- tied to GND for single-ended operation

# Output connections
u1[3] += NC     # OUTL not used

# Gate Resistor (Driver OUT -> GATE)
# Create a net for the driver output to avoid illegal augmented assignment with function calls
drv_out = Net("DRV_OUT")
u1[2] += drv_out

r_gate = R_0805(value="10")
drv_out += r_gate[1]
r_gate[2] += gate

# Decoupling capacitor for VCC
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
