from skidl import *

# Define nets
vbus    = Net("VBUS+")
vsw     = Net("VSW")
gnd     = Net("GND")
gate_h  = Net("GATE_H")
gate_l  = Net("GATE_L")

# Kelvin source nets (driver return reference in a real design)
qh_ks   = Net("QH_KS")
ql_ks   = Net("QL_KS")

# High-side MOSFET (TO-247-4 SiC)
qh = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
qh[1] += vbus          # Drain → VBUS+
qh[2] += vsw           # Source → switch node
qh[3] += qh_ks         # Kelvin Source → dedicated driver-return net
# Gate through series resistor
r_gh = Part("test", "R", value="10k", footprint="test:R_0805")
gate_h += r_gh[1]
r_gh[2] += qh[4]

# Low-side MOSFET (TO-247-4 SiC)
ql = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
ql[1] += vsw           # Drain → switch node
ql[2] += gnd           # Source → power ground
ql[3] += ql_ks         # Kelvin Source → dedicated driver-return net
# Gate through series resistor
r_gl = Part("test", "R", value="10k", footprint="test:R_0805")
gate_l += r_gl[1]
r_gl[2] += ql[4]

# Decoupling capacitors: 8x 100nF on VBUS+ to GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
