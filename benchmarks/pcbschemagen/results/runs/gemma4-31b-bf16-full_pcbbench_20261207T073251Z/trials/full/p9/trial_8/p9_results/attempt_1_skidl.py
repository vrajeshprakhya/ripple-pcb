from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h   = Net("KS_H") # Kelvin Source High
ks_l   = Net("KS_L") # Kelvin Source Low

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
qh[1] += vbus_p   # Drain
qh[2] += vsw      # Source
qh[3] += ks_h     # Kelvin Source
qh[4] += Net("QH_G") # Gate (via resistor)

# Low-Side MOSFET
ql = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
ql[1] += vsw      # Drain
ql[2] += gnd      # Source
ql[3] += ks_l     # Kelvin Source
ql[4] += Net("QL_G") # Gate (via resistor)

# Gate Resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h += rg_h[1]
rg_h[2] += qh[4]

gate_l += rg_l[1]
rg_l[2] += ql[4]

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

# Ensure Kelvin Source for Low Side is tied to GND for reference
ks_l += gnd

ERC()
