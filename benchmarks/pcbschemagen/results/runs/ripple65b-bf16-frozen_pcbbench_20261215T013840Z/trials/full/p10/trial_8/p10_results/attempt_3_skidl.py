from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p   = Net("VBUS+")     # 400 V input bus (positive)
vsw      = Net("VSW")       # Switching node (power source of HS MOSFET)
gate_h   = Net("GATE_H")    # High-side gate drive input
gate_l   = Net("GATE_L")    # Low-side gate drive input
pgnd     = Net("PGND")      # Power ground (power source of LS MOSFET)

# Kelvin source return nets (separate from power source nets)
vsw_ks   = Net("VSW_KS")    # HS MOSFET Kelvin source return
pgnd_ks  = Net("PGND_KS")   # LS MOSFET Kelvin source return

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series between drive signal and MOSFET gate)
# ============================================================
gate_h_r = R_0805(value="10")
gate_l_r = R_0805(value="10")

gate_h += gate_h_r[1]
gate_l += gate_l_r[1]

# ============================================================
# High-side TOLL SiC MOSFET  (IMT65R033M2H)
#   pin 1       = G   (gate)
#   pin 2       = KS  (Kelvin source)
#   pins 3-9    = S   (source)
#   pins 10-12  = D   (drain)
# ============================================================
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1]                   += gate_h_r[2]   # Gate via series resistor
q1[2]                   += vsw_ks        # Kelvin source -> dedicated KS net
q1[3, 4, 5, 6, 7, 8, 9] += vsw           # All power source pins -> VSW
q1[10, 11, 12]          += vbus_p        # All drain pins -> VBUS+

# ============================================================
# Low-side TOLL SiC MOSFET  (IMT65R033M2H)
# ============================================================
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1]                   += gate_l_r[2]   # Gate via series resistor
q2[2]                   += pgnd_ks       # Kelvin source -> dedicated KS net
q2[3, 4, 5, 6, 7, 8, 9] += pgnd          # All power source pins -> PGND
q2[10, 11, 12]          += vsw           # All drain pins -> VSW

# ============================================================
# VBUS high-dv/dt decoupling: >= 8 x 100 nF MLCC
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += pgnd

ERC()
