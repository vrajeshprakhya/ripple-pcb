from skidl import *

# Define nets
vbus_p = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# Dedicated Kelvin source nets (separate from power source nets)
ks_q1 = Net("KS_Q1")   # High-side MOSFET Kelvin source
ks_q2 = Net("KS_Q2")   # Low-side MOSFET Kelvin source

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate MOSFETs (TOLT SiC MOSFETs)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # High-side
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # Low-side

# --- High-side MOSFET ---
# Drain pins -> VBUS+
q1[9,10,11,12,13,14,15,16] += vbus_p
# Power source pins -> VSW (NOT the KS pin)
q1[1,2,3,4,5,6] += vsw
# Kelvin source pin -> dedicated KS net (driver return point)
q1[7] += ks_q1

# --- Low-side MOSFET ---
# Drain pins -> VSW
q2[9,10,11,12,13,14,15,16] += vsw
# Power source pins -> GND (NOT the KS pin)
q2[1,2,3,4,5,6] += gnd
# Kelvin source pin -> dedicated KS net (driver return point)
q2[7] += ks_q2

# --- Gate resistors ---
r_gate_h = R_0805(value="10k")
r_gate_l = R_0805(value="10k")
gate_h += r_gate_h[1]
r_gate_h[2] += q1[8]
gate_l += r_gate_l[1]
r_gate_l[2] += q2[8]

# --- Decoupling capacitors on VBUS+ to GND (8 caps for high dv/dt) ---
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
