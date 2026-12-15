from skidl import *

# Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
pgnd = Net("PGND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# High-side MOSFET (TO-247-4 SiC)
q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_h[1] += vbus   # Drain
q_h[2] += vsw    # Source
q_h[3] += vsw    # Kelvin Source
q_h[4] += gate_h # Gate

# Low-side MOSFET (TO-247-4 SiC)
q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_l[1] += vsw    # Drain
q_l[2] += pgnd   # Source
q_l[3] += pgnd   # Kelvin Source
q_l[4] += gate_l # Gate

# Decoupling capacitors (8x 100nF) on VBUS+ to PGND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += pgnd

ERC()
