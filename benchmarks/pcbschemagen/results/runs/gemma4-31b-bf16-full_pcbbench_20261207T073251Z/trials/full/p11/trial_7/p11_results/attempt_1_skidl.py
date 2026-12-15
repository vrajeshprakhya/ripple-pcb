from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOSFET_TOLT = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Instantiate MOSFETs
q_high = MOSFET_TOLT()
q_low = MOSFET_TOLT()

# High-side MOSFET Connections
q_high[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
q_high[1, 2, 3, 4, 5, 6] += vsw                  # Sources to VSW
# Kelvin Source for high-side is usually tied to the high-side driver return.
# Since the driver is external, we leave pin 7 as the reference for GATE_H.
q_high[7] += Net("HS_KELVIN") 

# Low-side MOSFET Connections
q_low[9, 10, 11, 12, 13, 14, 15, 16] += vsw      # Drains to VSW
q_low[1, 2, 3, 4, 5, 6] += gnd                   # Sources to GND
q_low[7] += gnd                                  # Kelvin Source to GND

# Gate Resistors
rg_h = R_0805(value="4.7")
rg_l = R_0805(value="4.7")

gate_h_in += rg_h[1]
rg_h[2] += q_high[8]

gate_l_in += rg_l[1]
rg_l[2] += q_low[8]

# High dv/dt Decoupling Capacitors (8 units)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
