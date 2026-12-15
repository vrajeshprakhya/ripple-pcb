from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin Source nets to avoid topology violations
hs_ks = Net("HS_KS")
ls_ks = Net("LS_KS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
q_high = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_high[2] += hs_ks               # Kelvin Source (dedicated net)
q_high[3,4,5,6,7,8,9] += vsw    # Source pins (power path)
q_high[10,11,12] += vbus_p      # Drain pins (power path)

# Low-Side MOSFET
q_low = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_low[2] += ls_ks               # Kelvin Source (dedicated net)
q_low[3,4,5,6,7,8,9] += gnd     # Source pins (power path)
q_low[10,11,12] += vsw          # Drain pins (power path)

# Gate resistors for damping (E24 value 1k)
rg_h = R_0805(value="1k")
rg_l = R_0805(value="1k")

# Connect Gate Path: Input -> Resistor -> MOSFET Gate
gate_h += rg_h[1]
rg_h[2] += q_high[1]

gate_l += rg_l[1]
rg_l[2] += q_low[1]

# High dv/dt Decoupling: 8 Film Capacitors across VBUS+ and GND
# These are placed on the power GND, not the Kelvin Source GND
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
