from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
# Using Part("test", "PartName", footprint="test:FootprintName") as per instructions
MOS_T = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
C_FILM_T = Part("test", "C_film", footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# High-Side MOSFET
q_high = MOS_T()
q_high[1] += gate_h
q_high[2] += vsw
q_high[3] += vsw
q_high[4] += vsw
q_high[5] += vsw
q_high[6] += vsw
q_high[7] += vsw
q_high[8] += vsw
q_high[9] += vsw
q_high[10] += vbus_p
q_high[11] += vbus_p
q_high[12] += vbus_p

# Low-Side MOSFET
q_low = MOS_T()
q_low[1] += gate_l
q_low[2] += gnd
q_low[3] += gnd
q_low[4] += gnd
q_low[5] += gnd
q_low[6] += gnd
q_low[7] += gnd
q_low[8] += gnd
q_low[9] += gnd
q_low[10] += vsw
q_low[11] += vsw
q_low[12] += vsw

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_FILM_T()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

# Gate Pull-down resistors
r_pd_h = R_0805(value="10k")
r_pd_h[1] += gate_h
r_pd_h[2] += vsw

r_pd_l = R_0805(value="10k")
r_pd_l[1] += gate_l
r_pd_l[2] += gnd

ERC()
