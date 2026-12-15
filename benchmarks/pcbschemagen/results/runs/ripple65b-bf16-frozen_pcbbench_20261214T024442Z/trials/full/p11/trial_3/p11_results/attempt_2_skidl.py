from skidl import *

# ============================================
# Nets
# ============================================
vbus    = Net("VBUS+")
vsw     = Net("VSW")
gnd     = Net("GND")
gate_h  = Net("GATE_H")
gate_l  = Net("GATE_L")

# ============================================
# Templates
# ============================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================
# High-side MOSFET (TOLT, top-side cooled)
# ============================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VBUS+
q1[9,10,11,12,13,14,15,16] += vbus
# Source pins 1-6 -> VSW
q1[1,2,3,4,5,6] += vsw
# Kelvin source pin 7 -> VSW (low-inductance gate return)
q1[7] += vsw

# ============================================
# Low-side MOSFET (TOLT)
# ============================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VSW
q2[9,10,11,12,13,14,15,16] += vsw
# Source pins 1-6 -> GND
q2[1,2,3,4,5,6] += gnd
# Kelvin source pin 7 -> GND
q2[7] += gnd

# ============================================
# Gate drive: series resistors
# ============================================
r_gh = R_0805(value="10")
gate_h += r_gh[1]
r_gh[2] += q1[8]

r_gl = R_0805(value="10")
gate_l += r_gl[1]
r_gl[2] += q2[8]

# ============================================
# Gate pull-downs (gate never floats)
# ============================================
# HS: pull-down to source node (VSW), NOT to GND
r_pdh = R_0805(value="10k")
q1[8] += r_pdh[1]
r_pdh[2] += vsw

# LS: pull-down to GND
r_pdl = R_0805(value="10k")
q2[8] += r_pdl[1]
r_pdl[2] += gnd

# ============================================
# Decoupling: 8x 100nF + 2x 10uF  VBUS+ -> GND
# ============================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

c_bulk1 = C_0805(value="10uF")
c_bulk1[1] += vbus
c_bulk1[2] += gnd

c_bulk2 = C_0805(value="10uF")
c_bulk2[1] += vbus
c_bulk2[2] += gnd

ERC()
