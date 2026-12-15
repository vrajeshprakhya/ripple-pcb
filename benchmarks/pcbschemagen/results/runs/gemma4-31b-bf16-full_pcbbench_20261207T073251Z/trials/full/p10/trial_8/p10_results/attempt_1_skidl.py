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
q_high[1] += gate_h                  # Gate
q_high[2] += vsw                    # Kelvin Source (referenced to VSW for HS)
q_high[3,4,5,6,7,8,9] += vsw        # Source pins
q_high[10,11,12] += vbus_p          # Drain pins

# Low-Side MOSFET
q_low = MOS_PART()
q_low[1] += gate_l                  # Gate
q_low[2] += gnd                     # Kelvin Source (referenced to GND for LS)
q_low[3,4,5,6,7,8,9] += gnd         # Source pins
q_low[10,11,12] += vsw              # Drain pins

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_FILM_PART()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

# Gate Pull-down resistors to ensure MOSFETs stay OFF during power-up
# High side pull-down to its source (VSW), Low side to GND
r_pd_h = R_0805(value="10k")
r_pd_h[1] += gate_h
r_pd_h[2] += vsw

r_pd_l = R_0805(value="10k")
r_pd_l[1] += gate_l
r_pd_l[2] += gnd

ERC()
