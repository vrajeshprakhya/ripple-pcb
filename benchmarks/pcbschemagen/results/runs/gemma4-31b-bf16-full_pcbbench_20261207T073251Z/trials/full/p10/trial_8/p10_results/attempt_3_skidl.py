from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
MOS_PART = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
C_FILM_PART = Part("test", "C_film", footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# High-Side MOSFET
q_high = MOS_PART()
vbus_p += q_high[10]
vbus_p += q_high[11]
vbus_p += q_high[12]
vsw += q_high[2]
vsw += q_high[3]
vsw += q_high[4]
vsw += q_high[5]
vsw += q_high[6]
vsw += q_high[7]
vsw += q_high[8]
vsw += q_high[9]
gate_h += q_high[1]

# Low-Side MOSFET
q_low = MOS_PART()
vsw += q_low[10]
vsw += q_low[11]
vsw += q_low[12]
gnd += q_low[2]
gnd += q_low[3]
gnd += q_low[4]
gnd += q_low[5]
gnd += q_low[6]
gnd += q_low[7]
gnd += q_low[8]
gnd += q_low[9]
gate_l += q_low[1]

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_FILM_PART()
    vbus_p += c_dec[1]
    gnd += c_dec[2]

# Gate Pull-down resistors
r_pd_h = R_0805(value="10k")
gate_h += r_pd_h[1]
vsw += r_pd_h[2]

r_pd_l = R_0805(value="10k")
gate_l += r_pd_l[1]
gnd += r_pd_l[2]

ERC()
