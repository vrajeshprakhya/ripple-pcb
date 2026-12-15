from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")

# Define Signal/Driver Return Nets (Kelvin Sources)
# These must be separate from the power nets to avoid Kelvin violations
gnd_kelvin = Net("GND_KELVIN")
vsw_kelvin = Net("VSW_KELVIN")

# Define Gate Inputs
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                # Power Sources to VSW
qh[8] += gate_h                            # Gate
qh[7] += vsw_kelvin                        # Kelvin Source (Dedicated Net)

# Low-Side MOSFET
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw    # Drains to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                # Power Sources to GND
ql[8] += gate_l                            # Gate
ql[7] += gnd_kelvin                        # Kelvin Source (Dedicated Net)

# High dv/dt Loop Decoupling (8 capacitors)
# Connected across the main power rails
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
