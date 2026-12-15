from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_H")     # High-side Kelvin Source (Driver Return)
ks_l = Net("GND_KS")   # Low-side Kelvin Source (Isolated Driver Return)

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# 8 Decoupling capacitors for high dv/dt loop
for i in range(8):
    cap = C_film()
    cap[1] += vbus_p
    cap[2] += gnd

# High-Side MOSFET
q_high = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_high[1] += gate_h            # Gate
q_high[2] += ks_h              # Kelvin Source (Dedicated net)
q_high[3,4,5,6,7,8,9] += vsw   # Source pins to VSW
q_high[10,11,12] += vbus_p     # Drain pins to VBUS+

# Low-Side MOSFET
q_low = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_low[1] += gate_l             # Gate
q_low[2] += ks_l               # Kelvin Source (Dedicated net to avoid violation)
q_low[3,4,5,6,7,8,9] += gnd    # Source pins to GND
q_low[10,11,12] += vsw         # Drain pins to VSW

ERC()
