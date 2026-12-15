from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V DC bus input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Half-bridge switch node (output)
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series gate drive, Gate Resistor Rule)
# ============================================================
r_gh = R_0805(value="10k")
gate_h += r_gh[1]

r_gl = R_0805(value="10k")
gate_l += r_gl[1]

# ============================================================
# High-side SiC MOSFET (TO-247-4)
#   pin1 = Drain, pin2 = Source, pin3 = Kelvin Source, pin4 = Gate
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p        # Drain -> VBUS+
q1[2] += vsw           # Source -> VSW (switch node)
q1[3] += vsw           # Kelvin Source -> VSW (driver return point)
q1[4] += r_gh[2]       # Gate <- series gate resistor

# ============================================================
# Low-side SiC MOSFET (TO-247-4)
# ============================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw           # Drain -> VSW (switch node)
q2[2] += gnd           # Source -> GND
q2[3] += gnd           # Kelvin Source -> GND (driver return point)
q2[4] += r_gl[2]       # Gate <- series gate resistor

# ============================================================
# VBUS decoupling: 8x 100nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
