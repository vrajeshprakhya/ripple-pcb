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
q_high[1] += gate_h
q_high[2] += Net("HS_KELVIN_SRC") # Kelvin Source for HS driver return
q_high[3,4,5,6,7,8,9] += vsw
q_high[10,11,12] += vbus_p

# Low-Side MOSFET
q_low = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_low[1] += gate_l
q_low[2] += gnd # Kelvin Source for LS driver return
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

# Re-routing gate nets through resistors
# Note: In a real circuit, GATE_H would be the driver output
# We insert the resistor between the input net and the MOSFET gate
net_gate_h_drv = Net("GATE_H_DRV")
net_gate_l_drv = Net("GATE_L_DRV")

gate_h += rg_h[1]
rg_h[2] += q_high[1]

gate_l += rg_l[1]
rg_l[2] += q_low[1]

ERC()
