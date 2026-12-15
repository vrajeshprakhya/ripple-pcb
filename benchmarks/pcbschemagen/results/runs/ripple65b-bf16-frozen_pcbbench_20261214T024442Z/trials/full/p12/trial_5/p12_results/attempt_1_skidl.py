from skidl import *

# ---------- Nets ----------
vbus   = Net("VBUS+")     # 48 V input bus
vsw    = Net("VSW")       # Switch node (half-bridge output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Gate resistors (series with gates) ----------
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

gate_h += r_gh[1]
r_gh[2] += Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")[4]  # placeholder, replaced below

# ---------- High-side MOSFET (Q1) ----------
# Drain pins 5,6,7,8,9 -> VBUS+ ; Source pins 1,2,3 -> VSW ; Gate pin 4 -> r_gh
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5, 6, 7, 8, 9] += vbus     # Drain (all paralleled)
q1[1, 2, 3]       += vsw      # Source (all paralleled)
q1[4]             += r_gh[2]  # Gate through series resistor

# ---------- Low-side MOSFET (Q2) ----------
# Drain pins 5,6,7,8,9 -> VSW ; Source pins 1,2,3 -> GND ; Gate pin 4 -> r_gl
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5, 6, 7, 8, 9] += vsw      # Drain (all paralleled)
q2[1, 2, 3]       += gnd      # Source (all paralleled)
q2[4]             += r_gl[2]  # Gate through series resistor

# ---------- Low-side gate resistor drive ----------
gate_l += r_gl[1]

# ---------- VBUS decoupling: >= 8 caps for high dv/dt ----------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
