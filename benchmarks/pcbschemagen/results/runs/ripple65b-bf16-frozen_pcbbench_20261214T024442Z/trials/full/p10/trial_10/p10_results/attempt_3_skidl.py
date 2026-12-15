from skidl import *

# ============================================================
# Nets
# ============================================================
vbus    = Net("VBUS+")    # 400 V input rail
gate_h  = Net("GATE_H")   # High-side gate drive input
gate_l  = Net("GATE_L")   # Low-side gate drive input
vsw     = Net("VSW")      # Switch node (output, power source net)
gnd     = Net("GND")      # Power ground (power source net)

# Kelvin source nets (distinct net objects for KS pin only)
vsw_ks  = Net("VSW_KS")   # High-side Kelvin source terminal
gnd_ks  = Net("GND_KS")   # Low-side Kelvin source terminal

# ============================================================
# TOLL MOSFET template (IMT65R033M2H: 650V, 33mohm, TOLL)
#   Pin  1 : Gate
#   Pin  2 : KS (Kelvin Source)
#   Pin 3-9: Source (power)
#   Pin 10-12: Drain (tab)
# ============================================================
MOSFET_TOLL = Part("test", "IMT65R033M2H", TEMPLATE, footprint="test:IMT65R033M2H")

# ============================================================
# High-side MOSFET (drain -> VBUS+, source -> VSW)
# ============================================================
qh = MOSFET_TOLL()
qh[1] += gate_h                    # Gate      -> GATE_H
qh[2] += vsw_ks                    # KS        -> VSW_KS (Kelvin terminal)
qh[3,4,5,6,7,8,9] += vsw           # All Source pins -> VSW
qh[10,11,12] += vbus               # All Drain pins  -> VBUS+

# ============================================================
# Low-side MOSFET (drain -> VSW, source -> GND)
# ============================================================
ql = MOSFET_TOLL()
ql[1] += gate_l                    # Gate      -> GATE_L
ql[2] += gnd_ks                    # KS        -> GND_KS (Kelvin terminal)
ql[3,4,5,6,7,8,9] += gnd           # All Source pins -> GND
ql[10,11,12] += vsw                # All Drain pins  -> VSW

# ============================================================
# Gate resistors (series gate drive, 10 ohm)
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

rg_h = R_0805(value="10")
rg_h[1] += gate_h
rg_h[2] += qh[1]

rg_l = R_0805(value="10")
rg_l[1] += gate_l
rg_l[2] += ql[1]

# ============================================================
# VBUS+ decoupling capacitors (10 x 100nF, >= 8 required)
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(10):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
