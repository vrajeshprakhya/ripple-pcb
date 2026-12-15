from skidl import *

# ===================== Nets =====================
vbus   = Net("VBUS+")     # 400 V input bus
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switching output node
gnd    = Net("GND")       # Power ground
vs_h   = Net("VS_H")      # High-side driver return / Kelvin reference
vs_l   = Net("VS_L")      # Low-side driver return / Kelvin reference

# ===================== MOSFET Template =====================
# TO-247-4 SiC MOSFET: pin1=D(Drain), pin2=S(Source),
#                      pin3=KS(Kelvin Source), pin4=G(Gate)
Q = Part("test", "IMZA65R015M2H", TEMPLATE, footprint="test:IMZA65R015M2H")

# ===================== High-side MOSFET =====================
qh = Q()
qh[1] += vbus     # Drain      -> VBUS+
qh[2] += vsw      # Source     -> VSW (power path)
qh[3] += vs_h     # Kelvin Src -> dedicated driver-return net (NOT VSW)
qh[4] += gate_h   # Gate       -> GATE_H

# ===================== Low-side MOSFET =====================
ql = Q()
ql[1] += vsw      # Drain      -> VSW (power path)
ql[2] += gnd      # Source     -> GND (power path)
ql[3] += vs_l     # Kelvin Src -> dedicated driver-return net (NOT GND)
ql[4] += gate_l   # Gate       -> GATE_L

# ===================== Capacitor Template =====================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== 8x Decoupling Caps (High dv/dt Loop) =====================
# 4x from VBUS+ to GND  (DC-link decoupling)
for i in range(4):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

# 4x from VSW to GND  (output-stage decoupling)
for i in range(4):
    c = C_0805(value="100nF")
    c[1] += vsw
    c[2] += gnd

ERC()
