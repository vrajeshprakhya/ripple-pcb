from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")

# Define Gate Drive Nets (Signal)
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Define Kelvin Source Return Nets (Driver GNDs)
# These must remain separate from the power source nets to prevent Kelvin violation
gnd_drv_h = Net("GND_DRV_H")
gnd_drv_l = Net("GND_DRV_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
qh[1] += vbus_p      # Drain
qh[2] += vsw         # Source (Power Path)
qh[3] += gnd_drv_h   # Kelvin Source (Driver Return)
qh[4] += Net("QH_G") # Gate

# Low-Side MOSFET
ql = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
ql[1] += vsw         # Drain
ql[2] += gnd         # Source (Power Path)
ql[3] += gnd_drv_l   # Kelvin Source (Driver Return)
ql[4] += Net("QL_G") # Gate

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

ERC()
