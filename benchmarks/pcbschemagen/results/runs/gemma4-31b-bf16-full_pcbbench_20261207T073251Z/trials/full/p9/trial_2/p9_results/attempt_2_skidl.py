from skidl import *

# Define Power and Signal Nets
vbus_plus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Define separate Kelvin Source nets to avoid topology violations
qh_ks = Net("QH_KS")
ql_ks = Net("QL_KS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
# Pins: 1:D(Drain), 2:S(Source), 3:KS(Kelvin Source), 4:G(Gate)
qh = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
ql = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-Side MOSFET Connections
qh[1] += vbus_plus  # Drain to VBUS+
qh[2] += vsw       # Source to VSW (Power Path)
qh[3] += qh_ks     # Kelvin Source to separate return net (Driver Path)

# Low-Side MOSFET Connections
ql[1] += vsw       # Drain to VSW (Power Path)
ql[2] += gnd       # Source to GND (Power Path)
ql[3] += ql_ks     # Kelvin Source to separate return net (Driver Path)

# Gate Resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

# High-side drive: GATE_H -> RG -> Gate; Return is qh_ks
gate_h += rg_h[1]
rg_h[2] += qh[4]

# Low-side drive: GATE_L -> RG -> Gate; Return is ql_ks
gate_l += rg_l[1]
rg_l[2] += ql[4]

# High dv/dt Loop Decoupling (8 capacitors)
# Placed across the main power rails to suppress ringing
for i in range(8):
    c_dec = C_0805(value="1uF")
    c_dec[1] += vbus_plus
    c_dec[2] += gnd

ERC()
