from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 400 V DC bus (positive)
vsw    = Net("VSW")       # Switch node / half-bridge output
gate_h = Net("GATE_H")    # External high-side gate drive input
gate_l = Net("GATE_L")    # External low-side gate drive input
pgnd   = Net("PGND")      # Power ground reference

# ------------------------------------------------------------------
# MOSFETs: TO-247-3 650V SiC (IMW65R015M2H)
#   Pin 1 = Gate, Pin 2 = Drain, Pin 3 = Source
# ------------------------------------------------------------------
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # High-side
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # Low-side

# High-side MOSFET: Drain -> VBUS+, Source -> VSW
q1[2] += vbus_p
q1[3] += vsw

# Low-side MOSFET: Drain -> VSW, Source -> PGND
q2[2] += vsw
q2[3] += pgnd

# ------------------------------------------------------------------
# Gate resistors (series with external gate drive signals)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate_h = R_0805(value="10k")
r_gate_l = R_0805(value="10k")

gate_h += r_gate_h[1]
r_gate_h[2] += q1[1]      # High-side gate

gate_l += r_gate_l[1]
r_gate_l[2] += q2[1]      # Low-side gate

# ------------------------------------------------------------------
# VBUS decoupling: >= 8 capacitors for high dv/dt loop
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += pgnd

ERC()
