from skidl import *

# ---------- Nets ----------
vbus   = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin-source nets (separate from power source nets)
ks_h = Net("KS_H")   # Kelvin source return for high-side (driver GND2 path)
ks_l = Net("KS_L")   # Kelvin source return for low-side

# ---------- MOSFETs (TOLT 650V SiC, Kelvin source) ----------
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # High-side switch
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # Low-side switch

# High-side: Drain (9-16) -> VBUS+, Source (1-6) -> VSW, Kelvin Source (7) -> KS_H, Gate (8) -> gate_h
q1[9,10,11,12,13,14,15,16] += vbus
q1[1,2,3,4,5,6]            += vsw
q1[7]                       += ks_h
q1[8]                       += gate_h

# Low-side: Drain (9-16) -> VSW, Source (1-6) -> GND, Kelvin Source (7) -> KS_L, Gate (8) -> gate_l
q2[9,10,11,12,13,14,15,16] += vsw
q2[1,2,3,4,5,6]            += gnd
q2[7]                       += ks_l
q2[8]                       += gate_l

# ---------- Gate series resistors (10 ohm, R_0805) ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[8]

gate_l += r_gl[1]
r_gl[2] += q2[8]

# ---------- High dv/dt decoupling: 8 x 100nF on VBUS+ to GND ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
