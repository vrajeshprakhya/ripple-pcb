from skidl import *

# ============================================================
# Nets
# ============================================================
vbus    = Net("VBUS+")     # 48V input bus (positive)
vsw     = Net("VSW")       # Half-bridge switch node (output)
gate_h  = Net("GATE_H")    # High-side gate drive input
gate_l  = Net("GATE_L")    # Low-side gate drive input
gnd     = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate drive resistors (series + pull-down)
# ============================================================
r_gh      = R_0805(value="10")     # GATE_H series gate resistor
r_gl      = R_0805(value="10")     # GATE_L series gate resistor
r_gh_pd   = R_0805(value="10k")    # High-side gate pull-down
r_gl_pd   = R_0805(value="10k")    # Low-side gate pull-down

gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# High-side MOSFET (QFN-8 / TDSON-8, 80V)
#   Pins 1,2,3 = Source ; Pin 4 = Gate ; Pins 5,6,7,8,9 = Drain
# ============================================================
q_h = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_h[1,2,3]      += vsw        # Source -> switch node
q_h[5,6,7,8,9]  += vbus       # Drain -> VBUS+
q_h[4]          += r_gh[2]    # Gate <- series resistor from GATE_H
q_h[4]          += r_gh_pd[1] # Gate pull-down
r_gh_pd[2]      += gnd

# ============================================================
# Low-side MOSFET (QFN-8 / TDSON-8, 80V)
# ============================================================
q_l = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_l[1,2,3]      += gnd        # Source -> GND
q_l[5,6,7,8,9]  += vsw        # Drain -> switch node
q_l[4]          += r_gl[2]    # Gate <- series resistor from GATE_L
q_l[4]          += r_gl_pd[1] # Gate pull-down
r_gl_pd[2]      += gnd

# ============================================================
# 8x 100nF decoupling capacitors on VBUS+ (high dv/dt loop)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
