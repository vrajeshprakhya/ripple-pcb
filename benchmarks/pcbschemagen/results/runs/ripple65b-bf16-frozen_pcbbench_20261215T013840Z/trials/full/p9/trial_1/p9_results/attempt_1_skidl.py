from skidl import *

# ---------------------------------------------------------------------------
# Nets
# ---------------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 400 V input rail
vsw    = Net("VSW")       # Half-bridge switching node (output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ---------------------------------------------------------------------------
# High-side SiC MOSFET (TO-247-4)
#   Pin 1 = Drain, Pin 2 = Source, Pin 3 = Kelvin Source, Pin 4 = Gate
# ---------------------------------------------------------------------------
q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_h[1] += vbus_p    # Drain  -> VBUS+
q_h[2] += vsw       # Source -> VSW
q_h[3] += vsw       # Kelvin Source -> VSW (Kelvin return, tied to source)
q_h[4] += gate_h    # Gate   -> GATE_H

# ---------------------------------------------------------------------------
# Low-side SiC MOSFET (TO-247-4)
# ---------------------------------------------------------------------------
q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_l[1] += vsw       # Drain  -> VSW
q_l[2] += gnd       # Source -> GND
q_l[3] += gnd       # Kelvin Source -> GND
q_l[4] += gate_l    # Gate   -> GATE_L

# ---------------------------------------------------------------------------
# High dv/dt decoupling capacitors on VBUS+ (>= 8 required, using 10)
# ---------------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(10):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
