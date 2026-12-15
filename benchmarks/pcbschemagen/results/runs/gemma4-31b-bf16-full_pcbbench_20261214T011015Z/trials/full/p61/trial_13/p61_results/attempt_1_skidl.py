from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gate = Net("GATE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# P-MOSFET Reverse Polarity Protection
# BSC052N08NS5: 1,2,3=S; 4=G; 5,6,7,8,9=D
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin       # Source pins to VIN
q1[4] += gate            # Gate pin
q1[5, 6, 7, 8, 9] += vout # Drain pins to VOUT

# Gate Voltage Divider to pull Gate low relative to Source
r_gate_up = R_0805(value="10k")
r_gate_down = R_0805(value="10k")

vin += r_gate_up[1]
r_gate_up[2] += gate
gate += r_gate_down[1]
r_gate_down[2] += gnd

# TVS Protection (Input clamp)
# D[1]=Anode, D[2]=Cathode
tvs1 = D_SOD123()
tvs1[1] += gnd
tvs1[2] += vin

# Indicator LED on VOUT
# Using a diode as a simple LED indicator
led1 = D_SOD123()
r_led = R_0805(value="1k")

vout += r_led[1]
r_led[2] += led1[2] # Cathode
led1[1] += gnd      # Anode

# Output Decoupling
c_out = C_0805(value="100nF")
c_out[1] += vout
c_out[2] += gnd

ERC()
