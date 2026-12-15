from skidl import *

# ===================== Nets =====================
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== MOSFETs (TOLL, 650V SiC) =====================
# IMT65R033M2H pinout: 1=G, 2=KS, 3-9=S, 10-12=D
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")  # High-side
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")  # Low-side

# ===================== Gate resistors =====================
r1 = R_0805(value="10")     # Series gate resistor, high-side
r2 = R_0805(value="10")     # Series gate resistor, low-side
r3 = R_0805(value="10k")    # Gate-source hold-down, high-side
r4 = R_0805(value="10k")    # Gate-source hold-down, low-side

# ===================== High-side MOSFET connections =====================
gate_h += r1[1]             # GATE_H drives series resistor
r1[2] += q1[1]              # Series resistor to MOSFET gate
r3[1] += r1[2]              # Hold-down from gate node
r3[2] += vsw                # Hold-down to source (switch node)
q1[2] += vsw                # Kelvin Source -> switch node (driver return ref)
q1[3, 4, 5, 6, 7, 8, 9] += vsw   # All source pins -> switch node
q1[10, 11, 12] += vbus      # All drain pins -> VBUS+

# ===================== Low-side MOSFET connections =====================
gate_l += r2[1]             # GATE_L drives series resistor
r2[2] += q2[1]              # Series resistor to MOSFET gate
r4[1] += r2[2]              # Hold-down from gate node
r4[2] += gnd                # Hold-down to source (ground)
q2[2] += gnd                # Kelvin Source -> ground (driver return ref)
q2[3, 4, 5, 6, 7, 8, 9] += gnd   # All source pins -> ground
q2[10, 11, 12] += vsw       # All drain pins -> switch node

# ===================== VBUS high-dv/dt decoupling (>= 8 x 100nF) =====================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
