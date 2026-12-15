from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
hs_ks = Net("HS_KELVIN_SRC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
q_high = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_high[2] += hs_ks               # Kelvin Source
q_high[3,4,5,6,7,8,9] += vsw    # Source pins
q_high[10,11,12] += vbus_p      # Drain pins

# Low-Side MOSFET
q_low = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_low[2] += gnd                 # Kelvin Source
q_low[3,4,5,6,7,8,9] += gnd     # Source pins
q_low[10,11,12] += vsw          # Drain pins

# Gate resistors for damping (E24 value 1k)
rg_h = R_0805(value="1k")
rg_l = R_0805(value="1k")

# Connect Gate Path: Input -> Resistor -> MOSFET Gate
gate_h += rg_h[1]
rg_h[2] += q_high[1]

gate_l += rg_l[1]
rg_l[2] += q_low[1]

# High dv/dt Decoupling: 8 Film Capacitors across VBUS+ and GND
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
