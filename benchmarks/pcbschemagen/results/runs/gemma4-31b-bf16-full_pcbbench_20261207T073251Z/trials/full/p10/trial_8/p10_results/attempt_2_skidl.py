from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
# Note: Using Part("test", ...) as requested
MOS_PART = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
C_FILM_PART = Part("test", "C_film", footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# High-Side MOSFET
q_high = MOS_PART()
q_high[1] += gate_h
q_high[2] += vsw  # Kelvin Source
for pin in [3, 4, 5, 6, 7, 8, 9]:
    q_high[pin] += vsw
for pin in [10, 11, 12]:
    q_high[pin] += vbus_p

# Low-Side MOSFET
q_low = MOS_PART()
q_low[1] += gate_l
q_low[2] += gnd  # Kelvin Source
for pin in [3, 4, 5, 6, 7, 8, 9]:
    q_low[pin] += gnd
for pin in [10, 11, 12]:
    q_low[pin] += vsw

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_FILM_PART()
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
