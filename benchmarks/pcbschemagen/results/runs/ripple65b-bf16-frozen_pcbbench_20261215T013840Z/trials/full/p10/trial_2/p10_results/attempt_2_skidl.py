from skidl import *

# Nets
vbus     = Net("VBUS+")
gate_h   = Net("GATE_H")
gate_l   = Net("GATE_L")
vsw      = Net("VSW")
pgnd     = Net("PGND")
vsw_ks   = Net("VSW_KS")   # Kelvin source net for high-side
pgnd_ks  = Net("PGND_KS")  # Kelvin source net for low-side

# High-side MOSFET (TOLL package, Kelvin source)
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1] += gate_h              # Gate
q1[2] += vsw_ks              # Kelvin Source (separate low-inductance net)
q1[3,4,5,6,7,8,9] += vsw     # Power source pins (bulk switch node)
q1[10,11,12] += vbus         # Drain pins

# Low-side MOSFET (TOLL package, Kelvin source)
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1] += gate_l              # Gate
q2[2] += pgnd_ks             # Kelvin Source (separate low-inductance net)
q2[3,4,5,6,7,8,9] += pgnd    # Power source pins (bulk ground)
q2[10,11,12] += vsw          # Drain pins

# Decoupling capacitors on VBUS+ (8x 100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += pgnd

ERC()
