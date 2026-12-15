from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h_net = Net("GATE_H")
gate_l_net = Net("GATE_L")

# Dedicated Kelvin Source Nets to avoid topology violation
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
q_high = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_low = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# High-Side Connections
q_high[10, 11, 12] += vbus_p        # Drain to VBUS+
q_high[3, 4, 5, 6, 7, 8, 9] += vsw   # Power Source to VSW
q_high[2] += ks_h                    # Kelvin Source to dedicated KS_H net

# Low-Side Connections
q_low[10, 11, 12] += vsw            # Drain to VSW
q_low[3, 4, 5, 6, 7, 8, 9] += gnd    # Power Source to GND
q_low[2] += ks_l                    # Kelvin Source to dedicated KS_L net

# Gate Drive Path
rg_h = R_0805(value="4.7k")
rg_l = R_0805(value="4.7k")

gate_h_net += rg_h[1]
rg_h[2] += q_high[1]

gate_l_net += rg_l[1]
rg_l[2] += q_low[1]

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
