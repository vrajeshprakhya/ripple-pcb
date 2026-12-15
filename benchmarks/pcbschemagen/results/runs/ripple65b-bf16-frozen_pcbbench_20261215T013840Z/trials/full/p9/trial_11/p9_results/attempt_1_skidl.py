from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")     # 400 V DC bus (positive rail)
gnd    = Net("GND")       # Power ground reference
vsw    = Net("VSW")       # Half-bridge output node
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# High-side SiC MOSFET (TO-247-4): IMZA65R015M2H
#   Pin 1 = Drain, Pin 2 = Source, Pin 3 = Kelvin Source, Pin 4 = Gate
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus      # Drain   -> VBUS+
q1[2] += vsw       # Source  -> VSW
q1[3] += vsw       # Kelvin Source -> VSW (gate return reference for HS)
q1[4] += gate_h    # Gate    -> GATE_H

# ============================================================
# Low-side SiC MOSFET (TO-247-4): IMZA65R015M2H
# ============================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw       # Drain   -> VSW
q2[2] += gnd       # Source  -> GND
q2[3] += gnd       # Kelvin Source -> GND (gate return reference for LS)
q2[4] += gate_l    # Gate    -> GATE_L

# ============================================================
# DC-link decoupling bank for high dv/dt loop: 8 x 100 nF
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

for c in (c1, c2, c3, c4, c5, c6, c7, c8):
    c[1] += vbus
    c[2] += gnd

ERC()
