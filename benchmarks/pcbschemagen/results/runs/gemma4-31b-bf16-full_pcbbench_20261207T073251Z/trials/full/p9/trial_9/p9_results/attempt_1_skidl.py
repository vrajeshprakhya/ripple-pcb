from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side Connections
q_high[1] += vbus_p    # Drain -> VBUS+
q_high[2] += vsw       # Source -> VSW
# Gate path
rg_h = R_0805(value="4.7k")
gate_h += rg_h[1]
rg_h[2] += q_high[4]    # Gate
# Kelvin Source for high-side (connected to driver return, usually a floating net, 
# but for this schematic we define the pin connection)
ks_h = Net("KS_HIGH")
q_high[3] += ks_h

# Low-side Connections
q_low[1] += vsw        # Drain -> VSW
q_low[2] += gnd        # Source -> GND
# Gate path
rg_l = R_0805(value="4.7k")
gate_l += rg_l[1]
rg_l[2] += q_low[4]    # Gate
# Kelvin Source for low-side
q_low[3] += gnd        # Kelvin Source -> GND (Driver return)

# High dv/dt Decoupling (8 capacitors across VBUS+ and GND)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
