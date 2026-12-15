from skidl import *

# ---------- Nets ----------
vbus    = Net("VBUS+")
vsw     = Net("VSW")
vsw_ks  = Net("VSW_KS")    # Kelvin source reference for high-side
pgnd    = Net("PGND")
pgnd_ks = Net("PGND_KS")   # Kelvin source reference for low-side
gate_h  = Net("GATE_H")
gate_l  = Net("GATE_L")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Gate resistors (series with gate) ----------
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")
gate_h += r_gh[1]
gate_l += r_gl[1]

# ---------- High-side MOSFET (TOLT, top-side cooled) ----------
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus    # Drain pins -> VBUS+
q1[1,2,3,4,5,6]             += vsw     # Source pins -> VSW
q1[7]                       += vsw_ks  # Kelvin Source -> dedicated KS net
q1[8]                       += r_gh[2]  # Gate -> gate resistor

# ---------- Low-side MOSFET (TOLT, top-side cooled) ----------
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw     # Drain pins -> VSW
q2[1,2,3,4,5,6]             += pgnd    # Source pins -> PGND
q2[7]                       += pgnd_ks  # Kelvin Source -> dedicated KS net
q2[8]                       += r_gl[2]  # Gate -> gate resistor

# ---------- High dv/dt decoupling: 8x 100nF on VBUS+ ----------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += pgnd

ERC()
