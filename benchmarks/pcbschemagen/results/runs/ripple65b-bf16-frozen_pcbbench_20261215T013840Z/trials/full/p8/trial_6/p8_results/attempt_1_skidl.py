from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400V high-voltage bus (input)
vsw    = Net("VSW")       # Switching phase output
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series gate termination)
# ============================================================
gate_h_r = R_0805(value="10")
gate_h_r[1] += gate_h

gate_l_r = R_0805(value="10")
gate_l_r[1] += gate_l

# ============================================================
# High-side MOSFET (TO-247-3, 650V SiC)
#   Pin 1 = Gate, Pin 2 = Drain, Pin 3 = Source
# ============================================================
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[1] += gate_h_r[2]    # Gate via 10 ohm series resistor
q_hs[2] += vbus_p         # Drain to 400V bus
q_hs[3] += vsw            # Source to switching node

# ============================================================
# Low-side MOSFET (TO-247-3, 650V SiC)
# ============================================================
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[1] += gate_l_r[2]    # Gate via 10 ohm series resistor
q_ls[2] += vsw            # Drain to switching node
q_ls[3] += gnd            # Source to ground

# ============================================================
# VBUS decoupling capacitors (>= 8 required for high dv/dt)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
