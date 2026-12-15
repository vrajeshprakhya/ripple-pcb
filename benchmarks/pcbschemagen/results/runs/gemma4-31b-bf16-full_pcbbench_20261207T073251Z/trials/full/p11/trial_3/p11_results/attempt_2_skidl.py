from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")          # Power Source Ground
gnd_drv = Net("GND_DRV")   # Kelvin Driver Ground
vs_high = Net("VS_HIGH")   # High-side Driver Return
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_low = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET Connections
# All Drain pins together to VBUS+
q_high[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p 
# All Source pins together to VSW
q_high[1, 2, 3, 4, 5, 6] += vsw 
# Gate signal
q_high[8] += gate_h 
# Kelvin Source for high-side driver return (kept separate from VSW)
q_high[7] += vs_high 

# Low-side MOSFET Connections
# All Drain pins together to VSW
q_low[9, 10, 11, 12, 13, 14, 15, 16] += vsw 
# All Source pins together to Power Ground
q_low[1, 2, 3, 4, 5, 6] += gnd 
# Gate signal
q_low[8] += gate_l 
# Kelvin Source for low-side driver return (kept separate from GND)
q_low[7] += gnd_drv 

# Decoupling Capacitors (8 units for high dv/dt loop)
# Connected between the main power rails
for i in range(8):
    c = C_film()
    c[1] += vbus_p
    c[2] += gnd

ERC()
