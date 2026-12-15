from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # High-voltage DC bus input (400V)
vsw    = Net("VSW")       # Switching node (half-bridge output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # External high-side gate drive input
gate_l = Net("GATE_L")    # External low-side gate drive input

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side SiC MOSFET (TO-247-4): IMZA65R015M2H
#   Pin 1 = Drain, Pin 2 = Source, Pin 3 = Kelvin Source, Pin 4 = Gate
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p           # Drain → VBUS+
q1[2] += vsw              # Source → switching node
q1[3] += vsw              # Kelvin Source → switching node (Kelvin return)
q1[4] += Net("GATE_H_Q1") # Gate (driven through series resistor below)

# ============================================================
# Low-side SiC MOSFET (TO-247-4): IMZA65R015M2H
# ============================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw              # Drain → switching node
q2[2] += gnd              # Source → GND
q2[3] += gnd              # Kelvin Source → GND (Kelvin return)
q2[4] += Net("GATE_L_Q2") # Gate (driven through series resistor below)

# ============================================================
# Gate resistors (series between external driver and MOSFET gate)
# ============================================================
r_gh = R_0805(value="10k")
gate_h += r_gh[1]
r_gh[2] += q1[4]

r_gl = R_0805(value="10k")
gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# High dv/dt decoupling: 8x 100nF across VBUS+ and GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
