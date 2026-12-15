from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")     # 400 V DC bus input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node (output)
gnd    = Net("GND")       # Power ground

# Dedicated Kelvin source nets (separate from power source nets)
ks_hs  = Net("KS_HS")     # Kelvin source of high-side MOSFET
ks_ls  = Net("KS_LS")     # Kelvin source of low-side MOSFET

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series between gate drive and MOSFET gate)
# ============================================================
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

# ============================================================
# High-side MOSFET (TOLT top-side cooled SiC MOSFET)
#   Pins 1-6 : Source (power)      -> VSW
#   Pin  7   : Kelvin Source (KS)  -> KS_HS (separate net)
#   Pin  8   : Gate                -> series gate resistor
#   Pins 9-16: Drain (tab)         -> VBUS+
# ============================================================
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

q_hs[1,2,3,4,5,6] += vsw       # Power source -> switch node
q_hs[7] += ks_hs               # Kelvin source on its own net
q_hs[8] += r_gate_h[2]         # Gate -> series resistor
q_hs[9,10,11,12,13,14,15,16] += vbus   # Drain -> VBUS+

# ============================================================
# Low-side MOSFET (TOLT top-side cooled SiC MOSFET)
#   Pins 1-6 : Source (power)      -> GND
#   Pin  7   : Kelvin Source (KS)  -> KS_LS (separate net)
#   Pin  8   : Gate                -> series gate resistor
#   Pins 9-16: Drain (tab)         -> VSW
# ============================================================
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

q_ls[1,2,3,4,5,6] += gnd       # Power source -> GND
q_ls[7] += ks_ls               # Kelvin source on its own net
q_ls[8] += r_gate_l[2]         # Gate -> series resistor
q_ls[9,10,11,12,13,14,15,16] += vsw   # Drain -> VSW

# ============================================================
# Gate drive inputs
# ============================================================
gate_h += r_gate_h[1]
gate_l += r_gate_l[1]

# ============================================================
# VBUS decoupling: >=8 x 100 nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
