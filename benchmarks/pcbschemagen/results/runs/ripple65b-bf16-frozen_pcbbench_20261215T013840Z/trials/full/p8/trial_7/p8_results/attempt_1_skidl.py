from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus   = Net("VBUS+")     # 400 V DC bus input
gnd    = Net("GND")       # Power ground (low-side source reference)
vsw    = Net("VSW")       # Switching phase output
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Gate resistors (series with each MOSFET gate)
# ------------------------------------------------------------------
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q_h_gate

gate_l += r_gl[1]
r_gl[2] += q_l_gate

# ------------------------------------------------------------------
# High-side MOSFET (TO-247-3): Drain -> VBUS+, Source -> VSW, Gate -> r_gh
# ------------------------------------------------------------------
q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_h[1] += r_gh[2]         # Gate
q_h[2] += vbus            # Drain
q_h[3] += vsw             # Source

# ------------------------------------------------------------------
# Low-side MOSFET (TO-247-3): Drain -> VSW, Source -> GND, Gate -> r_gl
# ------------------------------------------------------------------
q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_l[1] += r_gl[2]         # Gate
q_l[2] += vsw             # Drain
q_l[3] += gnd             # Source

# Alias nets used above for readability
q_h_gate = q_h[1]
q_l_gate = q_l[1]

# ------------------------------------------------------------------
# High dv/dt bus decoupling: >= 8 caps across VBUS+ and GND
# ------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
