from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400V input bus (positive)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node (output)
gnd    = Net("GND")       # Power ground
ks_h   = Net("KS_H")      # High-side Kelvin source
ks_l   = Net("KS_L")      # Low-side Kelvin source

# ============================================================
# High-side TOLT SiC MOSFET (IMLT65R015M2H)
#   Pins 1-6 : Source (power)
#   Pin  7   : Kelvin Source
#   Pin  8   : Gate
#   Pins 9-16: Drain
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p   # Drain -> VBUS+
q1[1, 2, 3, 4, 5, 6]               += vsw      # Source -> VSW
q1[7]                              += ks_h     # Kelvin source (isolated)
q1[8]                              += gate_h   # Gate -> GATE_H

# ============================================================
# Low-side TOLT SiC MOSFET (IMLT65R015M2H)
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9, 10, 11, 12, 13, 14, 15, 16] += vsw      # Drain -> VSW
q2[1, 2, 3, 4, 5, 6]               += gnd      # Source -> GND
q2[7]                              += ks_l     # Kelvin source (isolated)
q2[8]                              += gate_l    # Gate -> GATE_L

# ============================================================
# Gate resistors (series between control input and MOSFET gate)
# ============================================================
r_gh = Part("test", "R", value="10k", footprint="test:R_0805")
r_gl = Part("test", "R", value="10k", footprint="test:R_0805")

gate_h += r_gh[1]
r_gh[2] += q1[8]

gate_l += r_gl[1]
r_gl[2] += q2[8]

# ============================================================
# High-dv/dt decoupling: 8x 100nF across VBUS+/GND
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
