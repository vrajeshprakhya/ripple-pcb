from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")

# Define Kelvin Signal Nets (to avoid Kelvin violation)
# These nets provide the return path for the gate drivers
vsw_k = Net("VSW_K")  # Kelvin return for High-Side
gnd_k = Net("GND_K")   # Kelvin return for Low-Side

# Define Gate Signal Nets
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# --- High-Side MOSFET (QH) ---
# Power path: Drain to VBUS+, Source to VSW
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p
qh[1, 2, 3, 4, 5, 6] += vsw
# Kelvin Source: Separate from power source
qh[7] += vsw_k
# Gate path
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += qh[8]

# --- Low-Side MOSFET (QL) ---
# Power path: Drain to VSW, Source to GND
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw
ql[1, 2, 3, 4, 5, 6] += gnd
# Kelvin Source: Separate from power source
ql[7] += gnd_k
# Gate path
rg_l = R_0805(value="10")
gate_l += rg_l[1]
rg_l[2] += ql[8]

# --- Decoupling ---
# 8 capacitors for high dv/dt loop between VBUS+ and GND
for i in range(8):
    cap = C_film()
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
