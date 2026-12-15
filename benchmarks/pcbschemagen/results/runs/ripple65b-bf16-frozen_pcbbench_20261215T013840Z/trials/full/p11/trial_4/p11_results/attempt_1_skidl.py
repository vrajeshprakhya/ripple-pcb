from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")     # 400 V DC bus (input)
vsw    = Net("VSW")       # Half-bridge switch node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# ============================================================
# Component templates
# ============================================================
TOLT   = Part("test", "IMLT65R015M2H", TEMPLATE, footprint="test:IMLT65R015M2H")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series gate termination)
# ============================================================
r_gh = R_0805(value="10")   # High-side gate resistor
r_gl = R_0805(value="10")   # Low-side gate resistor

# ============================================================
# High-side MOSFET Q1  (TOLT 650V SiC)
#   Drain (pins 9-16) -> VBUS+
#   Source (pins 1-6) -> VSW
#   Kelvin Source (pin 7) -> VSW
#   Gate (pin 8) -> r_gh
# ============================================================
q1 = TOLT()
q1[9,10,11,12,13,14,15,16] += vbus    # Drain (tab) pins -> VBUS+
q1[1,2,3,4,5,6]            += vsw     # Source pins -> VSW
q1[7]                      += vsw     # Kelvin Source -> VSW (switch node)
q1[8]                      += r_gh[2] # Gate -> gate resistor

# ============================================================
# Low-side MOSFET Q2  (TOLT 650V SiC)
#   Drain (pins 9-16) -> VSW
#   Source (pins 1-6) -> GND
#   Kelvin Source (pin 7) -> GND
#   Gate (pin 8) -> r_gl
# ============================================================
q2 = TOLT()
q2[9,10,11,12,13,14,15,16] += vsw     # Drain (tab) pins -> VSW
q2[1,2,3,4,5,6]            += gnd     # Source pins -> GND
q2[7]                      += gnd     # Kelvin Source -> GND
q2[8]                      += r_gl[2] # Gate -> gate resistor

# ============================================================
# Gate drive inputs (external)
# ============================================================
gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# VBUS high-dv/dt decoupling: 8 x 100 nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
