from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")     # 48V input power rail
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node output
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side MOSFET (BSC052N08NS5, TDSON-8)
#   Pins 1,2,3 = Source
#   Pin  4     = Gate
#   Pins 5-9   = Drain
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3]   += vsw        # Sources -> VSW (half-bridge midpoint)
q1[5, 6, 7, 8, 9] += vbus   # Drains -> VBUS+

# ============================================================
# Low-side MOSFET (BSC052N08NS5, TDSON-8)
# ============================================================
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[1, 2, 3]   += gnd        # Sources -> GND
q2[5, 6, 7, 8, 9] += vsw    # Drains -> VSW

# ============================================================
# Gate resistors (series, per Gate Resistor Rule)
# ============================================================
r_gh = R_0805(value="10")
gate_h += r_gh[1]
r_gh[2] += q1[4]

r_gl = R_0805(value="10")
gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# Gate pull-down resistors (safe default OFF state)
# ============================================================
r_pd1 = R_0805(value="10k")
q1[4] += r_pd1[1]
r_pd1[2] += gnd

r_pd2 = R_0805(value="10k")
q2[4] += r_pd2[1]
r_pd2[2] += gnd

# ============================================================
# VBUS decoupling: 8x 100nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
