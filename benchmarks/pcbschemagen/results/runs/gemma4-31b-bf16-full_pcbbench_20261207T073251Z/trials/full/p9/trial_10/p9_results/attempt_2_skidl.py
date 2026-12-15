from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd_pwr = Net("GND_PWR")

# Define Signal/Kelvin Nets
gnd_sgnl = Net("GND_SGNL")
vsw_sgnl = Net("VSW_SGNL")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
ql = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side MOSFET Connections
qh[1] += vbus_p      # Drain -> VBUS+
qh[2] += vsw         # Source -> VSW (Power Path)
qh[3] += vsw_sgnl    # Kelvin Source -> VSW_SGNL (Signal Path)

# Low-side MOSFET Connections
ql[1] += vsw         # Drain -> VSW (Power Path)
ql[2] += gnd_pwr     # Source -> GND_PWR (Power Path)
ql[3] += gnd_sgnl    # Kelvin Source -> GND_SGNL (Signal Path)

# Gate Resistors
rg_h = R_0805(value="4.7k")
rg_l = R_0805(value="4.7k")

gate_h += rg_h[1]
rg_h[2] += qh[4]     # Gate

gate_l += rg_l[1]
rg_l[2] += ql[4]     # Gate

# High dv/dt Decoupling (8 capacitors)
# These must be on the power loop (VBUS+ to GND_PWR)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd_pwr

ERC()
