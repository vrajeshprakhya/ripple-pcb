from skidl import *

# ---------- Nets ----------
vbus_p  = Net("VBUS+")     # Input: high-voltage bus (400 V)
gate_h  = Net("GATE_H")    # Input: high-side gate drive
gate_l  = Net("GATE_L")    # Input: low-side gate drive
vsw     = Net("VSW")       # Output: switch node
pgnd    = Net("GND")       # Power ground

# ---------- High-side SiC MOSFET (TO-247-4) ----------
# IMZA65R015M2H pinout: 1=D(Drain) 2=S(Source) 3=KS(Kelvin Source) 4=G(Gate)
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p    # Drain -> VBUS+
q1[2] += vsw       # Source -> switch node
q1[3] += vsw       # Kelvin Source -> switch node (low-inductance source ref)
q1[4] += gate_h    # Gate -> GATE_H

# ---------- Low-side SiC MOSFET (TO-247-4) ----------
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw       # Drain -> switch node
q2[2] += pgnd      # Source -> GND
q2[3] += pgnd      # Kelvin Source -> GND (low-inductance source ref)
q2[4] += gate_l    # Gate -> GATE_L

# ---------- VBUS+ decoupling bank (high dv/dt) ----------
# 8 x 100nF ceramic caps between VBUS+ and GND
for i in range(8):
    c = Part("test", "C", value="100nF", footprint="test:C_0805")
    c[1] += vbus_p
    c[2] += pgnd

ERC()
