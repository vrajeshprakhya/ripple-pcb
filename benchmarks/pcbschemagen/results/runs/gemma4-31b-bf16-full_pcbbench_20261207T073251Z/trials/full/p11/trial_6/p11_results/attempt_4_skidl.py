from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_H")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOSFET = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Instantiate MOSFETs
qh = MOSFET() # High side
ql = MOSFET() # Low side

# --- High-Side MOSFET (qh) Explicit Connections ---
# Drains
qh[9] += vbus_p
qh[10] += vbus_p
qh[11] += vbus_p
qh[12] += vbus_p
qh[13] += vbus_p
qh[14] += vbus_p
qh[15] += vbus_p
qh[16] += vbus_p
# Sources
qh[1] += vsw
qh[2] += vsw
qh[3] += vsw
qh[4] += vsw
qh[5] += vsw
qh[6] += vsw
# Kelvin Source
qh[7] += ks_h
# Gate
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += qh[8]

# --- Low-Side MOSFET (ql) Explicit Connections ---
# Drains
ql[9] += vsw
ql[10] += vsw
ql[11] += vsw
ql[12] += vsw
ql[13] += vsw
ql[14] += vsw
ql[15] += vsw
ql[16] += vsw
# Sources
ql[1] += gnd
ql[2] += gnd
ql[3] += gnd
ql[4] += gnd
ql[5] += gnd
ql[6] += gnd
# Kelvin Source
ql[7] += gnd
# Gate
rg_l = R_0805(value="10")
gate_l += rg_l[1]
rg_l[2] += ql[8]

# --- Decoupling Capacitors ---
# 8x C_film between VBUS+ and GND
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
