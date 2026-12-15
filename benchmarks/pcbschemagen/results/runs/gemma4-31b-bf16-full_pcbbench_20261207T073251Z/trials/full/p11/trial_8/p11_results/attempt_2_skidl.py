from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")

# Define Dedicated Kelvin Source Nets (to avoid Kelvin violation)
vsw_ks = Net("VSW_KS")
gnd_ks = Net("GND_KS")

# Define Signal Nets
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

# Gate drive: Gate via resistor, Kelvin Source to dedicated signal return
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += qh[8]
qh[7] += vsw_ks  # Kelvin Source separated from vsw

# --- Low-Side MOSFET (QL) ---
# Power path: Drain to VSW, Source to GND
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw
ql[1, 2, 3, 4, 5, 6] += gnd

# Gate drive: Gate via resistor, Kelvin Source to dedicated signal return
rg_l = R_0805(value="10")
gate_l += rg_l[1]
rg_l[2] += ql[8]
ql[7] += gnd_ks  # Kelvin Source separated from gnd

# --- Decoupling Loop ---
# 8 capacitors across the high-voltage DC bus
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
