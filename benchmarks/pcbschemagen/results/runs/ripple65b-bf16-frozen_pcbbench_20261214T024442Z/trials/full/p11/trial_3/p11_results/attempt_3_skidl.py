from skidl import *

# ============================================
# Nets
# ============================================
vbus    = Net("VBUS+")
vsw     = Net("VSW")
gnd     = Net("GND")
gate_h  = Net("GATE_H")
gate_l  = Net("GATE_L")
# Dedicated Kelvin-source / driver-return nets (separate from power source nets)
vsw_ks  = Net("VSW_KS")
gnd_ks  = Net("GND_KS")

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
# Power source pins 1-6 -> VSW
q1[1,2,3,4,5,6] += vsw
# Kelvin source pin 7 -> dedicated driver-return net VSW_KS
q1[7] += vsw_ks

# ============================================
# Low-side MOSFET (TOLT)
# ============================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VSW
q2[9,10,11,12,13,14,15,16] += vsw
# Power source pins 1-6 -> GND
q2[1,2,3,4,5,6] += gnd
# Kelvin source pin 7 -> dedicated driver-return net GND_KS
q2[7] += gnd_ks

# ============================================
# Gate drive: series resistors (driver OUT -> gate)
# ============================================
r_gh = R_0805(value="10")
gate_h += r_gh[1]
r_gh[2] += q1[8]

r_gl = R_0805(value="10")
gate_l += r_gl[1]
r_gl[2] += q2[8]

# ============================================
# Gate pull-downs -> terminate on KELVIN SOURCE nets (driver return)
# ============================================
# HS: gate pull-down references the Kelvin source (driver return), not power source
r_pdh = R_0805(value="10k")
q1[8] += r_pdh[1]
r_pdh[2] += vsw_ks

# LS: gate pull-down references the Kelvin source
r_pdl = R_0805(value="10k")
q2[8] += r_pdl[1]
r_pdl[2] += gnd_ks

# ============================================
# Decoupling on VBUS+: 8x 100nF + 2x 10uF  VBUS+ -> GND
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
