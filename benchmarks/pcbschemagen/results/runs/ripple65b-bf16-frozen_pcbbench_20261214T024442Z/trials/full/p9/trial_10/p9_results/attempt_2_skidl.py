from skidl import *

# Nets
vbus   = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# Dedicated Kelvin-source return nets (driver returns, not tied to Source net)
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# High-side MOSFET
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus    # Drain
q1[2] += vsw     # Source
q1[3] += ks_h    # Kelvin Source -> dedicated driver return net
q1[4] += gate_h  # Gate

# Low-side MOSFET
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw     # Drain
q2[2] += gnd     # Source
q2[3] += ks_l    # Kelvin Source -> dedicated driver return net
q2[4] += gate_l  # Gate

# Decoupling capacitors for high dv/dt loop (8 x 100nF between VBUS+ and GND)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

for c in [c1, c2, c3, c4, c5, c6, c7, c8]:
    c[1] += vbus
    c[2] += gnd

ERC()
