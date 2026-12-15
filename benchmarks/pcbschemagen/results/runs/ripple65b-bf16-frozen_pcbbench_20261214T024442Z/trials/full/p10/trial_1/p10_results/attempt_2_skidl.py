from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")     # 400 V DC bus input
vsw    = Net("VSW")       # Switch node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# Dedicated Kelvin-source return nets.
# These are the low-inductance reference points for the external
# gate drivers. They are NOT tied to the power source pins.
ks_h = Net("KS_H")        # High-side Kelvin source (driver return)
ks_l = Net("KS_L")        # Low-side Kelvin source (driver return)

# ============================================================
# TOLL MOSFET template
# IMT65R033M2H pin map:
#   1  = G (Gate)
#   2  = KS (Kelvin Source)
#   3..9 = S (Source, parallel)
#   10..12 = D (Drain, parallel)
# ============================================================
Q_TOLL = Part("test", "IMT65R033M2H", TEMPLATE, footprint="test:IMT65R033M2H")

# ============================================================
# High-side MOSFET (drain to VBUS+, source to VSW,
#                   Kelvin source brought out separately)
# ============================================================
q1 = Q_TOLL()
q1[1] += gate_h                 # Gate
q1[2] += ks_h                   # Kelvin Source -> dedicated return net
q1[3,4,5,6,7,8,9] += vsw        # All power Source pins tied to VSW
q1[10,11,12] += vbus            # All Drain pins tied to VBUS+

# ============================================================
# Low-side MOSFET (drain to VSW, source to GND,
#                  Kelvin source brought out separately)
# ============================================================
q2 = Q_TOLL()
q2[1] += gate_l                 # Gate
q2[2] += ks_l                   # Kelvin Source -> dedicated return net
q2[3,4,5,6,7,8,9] += gnd        # All power Source pins tied to GND
q2[10,11,12] += vsw             # All Drain pins tied to VSW

# ============================================================
# Series gate resistors (Gate Resistor Rule)
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[1]

gate_l += r_gl[1]
r_gl[2] += q2[1]

# ============================================================
# High dv/dt decoupling: 8x 100 nF from VBUS+ to GND
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
