from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# Components
# P-MOSFET for reverse polarity protection
# Source: 1,2,3 | Gate: 4 | Drain: 5,6,7,8,9
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# Gate pull-down resistor to turn on the P-MOSFET
r_gate = R_0805(value="10k")

# TVS Protection Diode (Input)
d_tvs = D_BAT165()

# Indicator LED circuit (Output)
r_led = R_0805(value="4.7k")
d_led = D_BAT165()

# Decoupling capacitor for the output rail
c_out = C_0805(value="10uF")

# --- Connections ---

# MOSFET Connections
q1[1, 2, 3] += vin    # Source pins to VIN
q1[4] += r_gate[1]    # Gate to pull-down resistor
q1[5, 6, 7, 8, 9] += vout  # Drain pins to VOUT

# Gate pull-down
r_gate[2] += gnd

# TVS Diode (Cathode to VIN, Anode to GND)
d_tvs[2] += vin
d_tvs[1] += gnd

# Indicator LED (VOUT -> Resistor -> LED -> GND)
vout += r_led[1]
r_led[2] += d_led[2] # Cathode
d_led[1] += gnd      # Anode

# Output Decoupling
vout += c_out[1]
c_out[2] += gnd

ERC()
