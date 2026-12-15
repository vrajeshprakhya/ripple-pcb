from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V input bus (positive)
vsw    = Net("VSW")       # Half-bridge switch node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# Kelvin-source reference nets (reserved for gate-driver return / clean source sense).
# These MUST be distinct from the power Source nets.
ks_h = Net("KS_H")        # High-side Kelvin source reference
ks_l = Net("KS_L")        # Low-side Kelvin source reference

# ============================================================
# High-side TOLT MOSFET (IMLT65R015M2H)
#   Pins 1-6 : Source (power)
#   Pin  7   : Kelvin Source  -> KS_H (NOT VSW)
#   Pin  8   : Gate
#   Pins 9-16: Drain (tab)
# ============================================================
q_h = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_h[9,10,11,12,13,14,15,16] += vbus_p   # Drain -> VBUS+
q_h[1,2,3,4,5,6]            += vsw      # Power Source -> VSW
q_h[7]                      += ks_h     # Kelvin Source -> dedicated KS_H net
q_h[8]                      += gate_h   # Gate -> GATE_H

# ============================================================
# Low-side TOLT MOSFET (IMLT65R015M2H)
# ============================================================
q_l = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_l[9,10,11,12,13,14,15,16] += vsw      # Drain -> VSW
q_l[1,2,3,4,5,6]            += gnd      # Power Source -> GND
q_l[7]                      += ks_l     # Kelvin Source -> dedicated KS_L net
q_l[8]                      += gate_l   # Gate -> GATE_L

# ============================================================
# High dv/dt decoupling: 8x 100 nF MLCC from VBUS+ to GND
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
