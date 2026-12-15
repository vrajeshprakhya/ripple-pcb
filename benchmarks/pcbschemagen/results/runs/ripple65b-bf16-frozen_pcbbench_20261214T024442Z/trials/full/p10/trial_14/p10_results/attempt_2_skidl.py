from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")     # 400 V DC bus input
vsw    = Net("VSW")       # Half-bridge switching node (output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
ks1    = Net("KS1")       # Q1 Kelvin source return (driver VS terminal)
ks2    = Net("KS2")       # Q2 Kelvin source return (driver low-side return)

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side MOSFET (TOLL 650V SiC, Kelvin source)
#   Pins 1-6 : Source (power)
#   Pin  7   : Kelvin Source  -> dedicated KS1 net
#   Pin  8   : Gate
#   Pins 9-16: Drain (tab)
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus   # Drain -> VBUS+
q1[1,2,3,4,5,6]            += vsw    # Power source -> VSW
q1[7]                      += ks1    # Kelvin source -> dedicated KS1 net
q1[8]                      += gate_h # Gate -> GATE_H drive

# ============================================================
# Low-side MOSFET (TOLL 650V SiC, Kelvin source)
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw    # Drain -> VSW
q2[1,2,3,4,5,6]            += gnd    # Power source -> GND
q2[7]                      += ks2    # Kelvin source -> dedicated KS2 net
q2[8]                      += gate_l # Gate -> GATE_L drive

# ============================================================
# Gate resistors (series, 10 ohm) - control gate ringing
# ============================================================
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[8]

gate_l += r_gl[1]
r_gl[2] += q2[8]

# ============================================================
# High-dv/dt decoupling: 8 x 100nF across VBUS+ and GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
