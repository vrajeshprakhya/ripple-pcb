from skidl import *

# Nets
vbus_p = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# Dedicated Kelvin-source return nets (separate from power source nets)
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# MOSFETs (TOLL 650V SiC)
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# Gate resistors (10 ohm)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += qh[1]
gate_l += r_gl[1]
r_gl[2] += ql[1]

# High-side MOSFET connections
qh[2] += ks_h                    # Kelvin Source -> dedicated return net
qh[3,4,5,6,7,8,9] += vbus_p      # Power Source pins -> VBUS+
qh[10,11,12] += vsw              # Drain pins -> VSW

# Low-side MOSFET connections
ql[2] += ks_l                    # Kelvin Source -> dedicated return net
ql[3,4,5,6,7,8,9] += gnd         # Power Source pins -> GND
ql[10,11,12] += vsw              # Drain pins -> VSW

# Decoupling capacitors (8x 100nF on VBUS+ to GND)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
