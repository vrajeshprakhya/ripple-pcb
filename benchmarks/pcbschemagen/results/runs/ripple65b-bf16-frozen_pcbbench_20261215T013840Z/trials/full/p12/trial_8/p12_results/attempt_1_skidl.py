from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MOSFETs (half-bridge power stage)
#   BSC052N08NS5 pinout:
#     1,2,3 = Source
#     4     = Gate
#     5,6,7,8,9 = Drain
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")  # High-side
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")  # Low-side

# ============================================================
# Gate resistors (series, per Gate Resistor Rule)
# ============================================================
r_gate_h = R_0805(value="10k")
r_gate_l = R_0805(value="10k")

# ============================================================
# High-side MOSFET connections
# ============================================================
q1[5,6,7,8,9] += vbus_p      # Drain pins -> VBUS+
q1[1,2,3]     += vsw         # Source pins -> VSW (switch node)
q1[4]         += r_gate_h[2] # Gate -> series gate resistor
r_gate_h[1]   += gate_h      # Series gate resistor -> GATE_H

# ============================================================
# Low-side MOSFET connections
# ============================================================
q2[5,6,7,8,9] += vsw         # Drain pins -> VSW (switch node)
q2[1,2,3]     += gnd         # Source pins -> GND
q2[4]         += r_gate_l[2] # Gate -> series gate resistor
r_gate_l[1]   += gate_l      # Series gate resistor -> GATE_L

# ============================================================
# Gate-source pull-down resistors (keep MOSFETs off when floating)
# ============================================================
r_gs_h = R_0805(value="10k")
q1[4]  += r_gs_h[1]
r_gs_h[2] += vsw             # HS source is at VSW

r_gs_l = R_0805(value="10k")
q2[4]  += r_gs_l[1]
r_gs_l[2] += gnd             # LS source is at GND

# ============================================================
# Decoupling capacitors for high dv/dt loop (>= 8 required)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

# Bulk bus capacitor
c_bulk = C_0805(value="10uF")
c_bulk[1] += vbus_p
c_bulk[2] += gnd

ERC()
