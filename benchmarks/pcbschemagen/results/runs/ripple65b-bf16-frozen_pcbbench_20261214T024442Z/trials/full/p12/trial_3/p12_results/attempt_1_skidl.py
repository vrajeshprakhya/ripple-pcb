from skidl import *

# ----------------------------------------------------------------------
# Nets
# ----------------------------------------------------------------------
vbus   = Net("VBUS+")     # 48 V input bus
vsw    = Net("VSW")       # Switching node / output
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ----------------------------------------------------------------------
# Passive templates
# ----------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ----------------------------------------------------------------------
# Series gate resistors (Gate Resistor Rule)
# ----------------------------------------------------------------------
r_gh = R_0805(value="10k")     # GATE_H -> HS gate
r_gl = R_0805(value="10k")     # GATE_L -> LS gate
r_gh[1] += gate_h
r_gl[1] += gate_l

# ----------------------------------------------------------------------
# High-side MOSFET (BSC052N08NS5, 80 V)
#   Drain  = pins 5,6,7,8,9  -> VBUS+
#   Source = pins 1,2,3      -> VSW
#   Gate   = pin 4           -> r_gh[2]
# ----------------------------------------------------------------------
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5, 6, 7, 8, 9] += vbus      # Drain pins
q1[1, 2, 3]       += vsw       # Source pins
q1[4]             += r_gh[2]   # Gate through series resistor

# ----------------------------------------------------------------------
# Low-side MOSFET (BSC052N08NS5, 80 V)
#   Drain  = pins 5,6,7,8,9  -> VSW
#   Source = pins 1,2,3      -> GND
#   Gate   = pin 4           -> r_gl[2]
# ----------------------------------------------------------------------
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5, 6, 7, 8, 9] += vsw       # Drain pins
q2[1, 2, 3]       += gnd       # Source pins
q2[4]             += r_gl[2]   # Gate through series resistor

# ----------------------------------------------------------------------
# Gate pull-down resistors (keep MOSFETs OFF when inputs float)
# ----------------------------------------------------------------------
r_pdh = R_0805(value="10k")    # HS gate -> VSW (its source)
r_pdl = R_0805(value="10k")    # LS gate -> GND (its source)
r_pdh[1] += q1[4]
r_pdh[2] += vsw
r_pdl[1] += q2[4]
r_pdl[2] += gnd

# ----------------------------------------------------------------------
# VBUS high-dv/dt decoupling: 8 x 100 nF from VBUS+ to GND
# ----------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
