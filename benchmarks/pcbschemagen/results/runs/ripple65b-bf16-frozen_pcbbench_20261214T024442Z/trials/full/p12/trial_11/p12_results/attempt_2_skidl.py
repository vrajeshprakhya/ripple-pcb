from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 48 V input bus
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node (output)
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
MOS    = Part("test", "BSC052N08NS5", TEMPLATE, footprint="test:BSC052N08NS5")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side bank: 4x BSC052N08NS5 in parallel
#   Drain pins 5,6,7,8,9 -> VBUS+
#   Source pins 1,2,3    -> VSW
#   Gate pin 4           -> 1k series -> GATE_H, plus 10k pulldown to VSW
# ============================================================
for i in range(4):
    q = MOS()
    q[5, 6, 7, 8, 9] += vbus_p
    q[1, 2, 3]       += vsw

    rg = R_0805(value="1k")
    gate_h += rg[1]
    rg[2]  += q[4]

    rp = R_0805(value="10k")
    q[4] += rp[1]
    rp[2] += vsw

# ============================================================
# Low-side bank: 4x BSC052N08NS5 in parallel
#   Drain pins 5,6,7,8,9 -> VSW
#   Source pins 1,2,3    -> GND
#   Gate pin 4           -> 1k series -> GATE_L, plus 10k pulldown to GND
# ============================================================
for i in range(4):
    q = MOS()
    q[5, 6, 7, 8, 9] += vsw
    q[1, 2, 3]       += gnd

    rg = R_0805(value="1k")
    gate_l += rg[1]
    rg[2]  += q[4]

    rp = R_0805(value="10k")
    q[4] += rp[1]
    rp[2] += gnd

# ============================================================
# VBUS high-dv/dt decoupling: 8x 100nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
