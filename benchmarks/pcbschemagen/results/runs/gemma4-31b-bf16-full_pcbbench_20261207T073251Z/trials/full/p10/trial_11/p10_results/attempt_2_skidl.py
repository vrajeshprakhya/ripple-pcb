from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_H")      # Separate Kelvin Source net for High Side
gnd_ks = Net("GND_KS")  # Separate Kelvin Source net for Low Side to avoid violation

# Templates
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
qh[1] += gate_h
qh[2] += ks_h
qh[3, 4, 5, 6, 7, 8, 9] += vsw
qh[10, 11, 12] += vbus_p

# Low-Side MOSFET
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql[1] += gate_l
ql[2] += gnd_ks         # Connected to dedicated Kelvin return net
ql[3, 4, 5, 6, 7, 8, 9] += gnd  # Power source connected to power ground
ql[10, 11, 12] += vsw

# High dv/dt Loop Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
