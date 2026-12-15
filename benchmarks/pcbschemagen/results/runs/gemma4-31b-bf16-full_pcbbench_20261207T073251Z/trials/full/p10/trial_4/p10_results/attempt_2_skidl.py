from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
q_high = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
# Pin 1: Gate, Pin 2: Kelvin Source, Pins 3-9: Source, Pins 10-12: Drain
q_high[2] += Net("HS_KELVIN_SRC") 
q_high[3,4,5,6,7,8,9] += vsw
q_high[10,11,12] += vbus_p

# Low-Side MOSFET
q_low = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
# Pin 1: Gate, Pin 2: Kelvin Source, Pins 3-9: Source, Pins 10-12: Drain
q_low[2] += gnd 
q_low[3,4,5,6,7,8,9] += gnd
q_low[10,11,12] += vsw

# High dv/dt Decoupling: 8 Film Capacitors across VBUS+ and GND
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

# Gate resistors for damping (using E24 value 1k)
rg_h = R_0805(value="1k")
rg_l = R_0805(value="1k")

# Connect: GATE_H -> rg_h -> q_high[1]
gate_h += rg_h[1]
rg_h[2] += q_high[1]

# Connect: GATE_L -> rg_l -> q_low[1]
gate_l += rg_l[1]
rg_l[2] += q_low[1]

ERC()
