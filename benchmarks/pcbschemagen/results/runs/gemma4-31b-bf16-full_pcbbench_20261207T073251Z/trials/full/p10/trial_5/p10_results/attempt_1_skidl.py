from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
# Kelvin Source return for High Side (floating relative to GND)
vsw_kelvin = Net("VSW_KELVIN") 

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# --- High Side MOSFET (QH) ---
qh[1] += R_0805(value="10")(1) # Gate resistor
R_0805(value="10")[2] += gate_h # Connect to GATE_H
qh[2] += vsw_kelvin            # Kelvin Source
qh[3,4,5,6,7,8,9] += vsw       # Power Source
qh[10,11,12] += vbus_p         # Drain

# --- Low Side MOSFET (QL) ---
ql[1] += R_0805(value="10")(1) # Gate resistor
R_0805(value="10")[2] += gate_l # Connect to GATE_L
ql[2] += gnd                   # Kelvin Source
ql[3,4,5,6,7,8,9] += gnd       # Power Source
ql[10,11,12] += vsw            # Drain

# --- Decoupling Capacitors (8 units for high dv/dt loop) ---
for i in range(8):
    c = C_film(value="1uF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
