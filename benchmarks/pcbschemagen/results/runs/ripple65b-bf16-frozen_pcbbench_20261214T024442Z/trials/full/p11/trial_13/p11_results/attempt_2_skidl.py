from skidl import *

# ===================== Nets =====================
vbus_p = Net("VBUS+")     # 400 V input bus (positive)
vsw    = Net("VSW")       # Half-bridge output / switch node
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
pgnd   = Net("PGND")      # Power ground

# Dedicated Kelvin source nets (separate from power source nets)
ks_hs  = Net("KS_HS")     # High-side Kelvin source (clean return for HS gate)
ks_ls  = Net("KS_LS")     # Low-side Kelvin source (clean return for LS gate)

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== High-side MOSFET (TOLT) =====================
# IMLT65R015M2H: pins 1-6 = S (power source), pin 7 = KS (Kelvin source),
# pin 8 = G (gate), pins 9-16 = D (drain)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[1, 2, 3, 4, 5, 6] += vsw              # Power Source pins -> VSW
q1[7]                 += ks_hs            # Kelvin Source -> separate clean net
q1[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drain pins -> VBUS+

# ===================== Low-side MOSFET (TOLT) =====================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[1, 2, 3, 4, 5, 6] += pgnd             # Power Source pins -> PGND
q2[7]                 += ks_ls            # Kelvin Source -> separate clean net
q2[9, 10, 11, 12, 13, 14, 15, 16] += vsw  # Drain pins -> VSW

# ===================== Gate resistors =====================
r_gh = R_0805(value="10k")   # High-side gate series resistor
r_gl = R_0805(value="10k")   # Low-side gate series resistor

gate_h += r_gh[1]
r_gh[2]  += q1[8]            # GATE_H -> R -> q1 gate

gate_l += r_gl[1]
r_gl[2]  += q2[8]            # GATE_L -> R -> q2 gate

# ===================== VBUS decoupling (>= 8 caps) =====================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += pgnd

ERC()
