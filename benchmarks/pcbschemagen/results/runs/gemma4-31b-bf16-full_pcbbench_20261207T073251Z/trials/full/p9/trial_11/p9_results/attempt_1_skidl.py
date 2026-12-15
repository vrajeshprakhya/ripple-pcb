from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs (TO-247-4)
# Pins: 1:Drain, 2:Source, 3:Kelvin Source, 4:Gate
qh = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
ql = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# Half-Bridge Power Connections
qh[1] += vbus_p    # High-side Drain to VBUS+
qh[2] += vsw       # High-side Source to VSW
ql[1] += vsw       # Low-side Drain to VSW
ql[2] += gnd       # Low-side Source to GND

# Gate Drive Connections with damping resistors
rh = R_0805(value="10")
rl = R_0805(value="10")

gate_h += rh[1]
rh[2]   += qh[4]   # High-side Gate

gate_l += rl[1]
rl[2]   += ql[4]   # Low-side Gate

# Kelvin Source Connections (as per Kelvin Source Rule)
# These pins serve as the local ground references for the gate drivers
# qh[3] is the reference for GATE_H
# ql[3] is the reference for GATE_L
# In this specific task, we ensure they are physically separate from power source pins.
# No further connection needed as they are the driver return points.

# High dv/dt Decoupling: 8 Film Capacitors between VBUS+ and GND
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
