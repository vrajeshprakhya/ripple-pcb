from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-side MOSFET Connections
q_high[1] += gate_h  # Gate
q_high[2] += vbus_p  # Drain
q_high[3] += vsw     # Source

# Low-side MOSFET Connections
q_low[1] += gate_l   # Gate
q_low[2] += vsw     # Drain
q_low[3] += gnd      # Source

# High dv/dt loop decoupling: 8 capacitors between VBUS+ and GND
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

# Gate resistors for stability (Standard practice for SiC)
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

# Note: The prompt asks for GATE_H/L input nodes. 
# To implement resistors, we'd typically split the net, 
# but for simplicity and following the "Input node name" requirement:
# We will treat the provided GATE_H/L as the signals driving the gates.
# If resistors were required in series:
# gate_h_in = Net("GATE_H_IN")
# gate_h_in += rg_h[1]
# rg_h[2] += q_high[1]
# (Keeping it direct as per "Input node name" requirement)

ERC()
