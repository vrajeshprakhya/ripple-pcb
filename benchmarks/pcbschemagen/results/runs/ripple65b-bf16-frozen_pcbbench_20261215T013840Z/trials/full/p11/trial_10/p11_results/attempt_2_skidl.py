from skidl import *

# ---------------- Nets ----------------
vbus_p   = Net("VBUS+")
vsw      = Net("VSW")
vsw_ks   = Net("VSW_KS")
gate_h   = Net("GATE_H")
gate_l   = Net("GATE_L")
gnd      = Net("GND")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# ---------------- MOSFET (TOLT SiC) ----------------
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Drain pins 9-16 -> VBUS+
q1[9,10,11,12,13,14,15,16] += vbus_p
# Power source pins 1-6 -> VSW
q1[1,2,3,4,5,6] += vsw
# Kelvin source pin 7 -> isolated low-inductance net
q1[7] += vsw_ks
# Gate pin 8 -> through series gate resistor
q1[8] += gate_h

# ---------------- Gate resistors ----------------
# Series gate resistor for high-side drive
r_gate_h = R_0805(value="10k")
gate_h += r_gate_h[1]
r_gate_h[2] += q1[8]

# Gate-to-source resistor (turn-off path) from gate to Kelvin source
r_gks = R_0805(value="10k")
r_gks[1] += q1[8]
r_gks[2] += vsw_ks

# Low-side gate return resistor (GATE_L -> Kelvin source)
r_gate_l = R_0805(value="10k")
gate_l += r_gate_l[1]
r_gate_l[2] += vsw_ks

# ---------------- VBUS Decoupling (>=8 caps) ----------------
# 8 x 100nF ceramic decoupling caps on VBUS+ to GND
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

# Bulk decoupling
c_film_bulk = C_film(value="1uF")
c_film_bulk[1] += vbus_p
c_film_bulk[2] += gnd

c_bulk = C_0805(value="10uF")
c_bulk[1] += vbus_p
c_bulk[2] += gnd

# Kelvin-source local decoupling (avoids inductance in VSW return)
c_ks = C_0805(value="100nF")
c_ks[1] += vsw_ks
c_ks[2] += gnd

# Switching-node damping network
r_sn = R_0805(value="47k")
c_sn = C_0805(value="100nF")
r_sn[1] += vsw
r_sn[2] += c_sn[1]
c_sn[2] += gnd

# ---------------- Gate drive return (Kelvin) ----------------
# GATE_H return reference at Kelvin source
r_gate_h_ret = R_0805(value="10k")
r_gate_h_ret[1] += gate_h
r_gate_h_ret[2] += vsw_ks

ERC()
