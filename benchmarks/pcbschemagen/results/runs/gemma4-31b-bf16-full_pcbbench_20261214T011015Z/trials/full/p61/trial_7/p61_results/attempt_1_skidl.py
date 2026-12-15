from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
gate = Net("GATE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# MOSFET: BSC052N08NS5
# Pins: 1,2,3=S; 4=G; 5,6,7,8,9=D
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin      # Source to VIN
q1[4] += gate           # Gate to divider
q1[5, 6, 7, 8, 9] += vout # Drain to VOUT

# Gate Divider
r_gate_up = R_0805(value="10k")
r_gate_dn = R_0805(value="10k")
vin += r_gate_up[1]
r_gate_up[2] += gate
gate += r_gate_dn[1]
r_gate_dn[2] += gnd

# TVS Protection (TPD4E05U06)
# Pin 1: D1+, Pin 3: GND, Pin 8: GND, others NC
tvs1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tvs1[1] += vin
tvs1[3] += gnd
tvs1[8] += gnd
tvs1[2] += NC
tvs1[4] += NC
tvs1[5] += NC
tvs1[6] += NC
tvs1[7] += NC
tvs1[9] += NC
tvs1[10] += NC

# Indicator LED circuit
r_led = R_0805(value="1k")
led1 = D_BAT165() # Using the available diode as an indicator
vout += r_led[1]
r_led[2] += led1[2] # Anode
led1[1] += gnd      # Cathode

# Decoupling capacitor on VOUT
c_dec = C_0805(value="100nF")
c_dec[1] += vout
c_dec[2] += gnd

ERC()
