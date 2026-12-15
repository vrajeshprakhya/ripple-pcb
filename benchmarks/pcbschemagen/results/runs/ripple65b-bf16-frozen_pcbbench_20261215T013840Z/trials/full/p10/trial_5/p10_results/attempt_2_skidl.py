from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p   = Net("VBUS+")     # 400 V DC bus input
vsw      = Net("VSW")       # Half-bridge switching output (power source node)
gnd      = Net("GND")       # Power ground (low-side power source node)

# Dedicated Kelvin-source return nets (separate from power source nets).
# These tie to the power source only at the PCB layout, never in the schematic.
vsw_ks   = Net("VSW_KS")    # High-side driver return reference (Kelvin source)
gnd_ks   = Net("GND_KS")    # Low-side driver return reference (Kelvin source)

gate_h   = Net("GATE_H")    # High-side gate drive input
gate_l   = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
Q_TOLL = Part("test", "IMT65R033M2H", TEMPLATE, footprint="test:IMT65R033M2H")

# ============================================================
# Gate resistors (series between gate-drive input and MOSFET gate)
# ============================================================
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# High-side TOLL MOSFET  (IMT65R033M2H)
#   pin 1        = Gate
#   pin 2        = Kelvin Source (KS)  -> separate VSW_KS net
#   pins 3-9     = Source              -> power VSW net
#   pins 10-12   = Drain               -> VBUS+
# ============================================================
q1 = Q_TOLL()
q1[1]  += r_gh[2]                          # Gate via series resistor
q1[2]  += vsw_ks                           # KS pin -> Kelvin return net (NOT power VSW)
q1[3,4,5,6,7,8,9] += vsw                   # All power Source pins -> VSW
q1[10,11,12] += vbus_p                     # All Drain pins -> VBUS+

# ============================================================
# Low-side TOLL MOSFET  (IMT65R033M2H)
#   pin 1        = Gate
#   pin 2        = Kelvin Source (KS)  -> separate GND_KS net
#   pins 3-9     = Source              -> power GND net
#   pins 10-12   = Drain               -> VSW
# ============================================================
q2 = Q_TOLL()
q2[1]  += r_gl[2]                          # Gate via series resistor
q2[2]  += gnd_ks                           # KS pin -> Kelvin return net (NOT power GND)
q2[3,4,5,6,7,8,9] += gnd                   # All power Source pins -> GND
q2[10,11,12] += vsw                        # All Drain pins -> VSW

# ============================================================
# VBUS decoupling: >= 8 caps for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
