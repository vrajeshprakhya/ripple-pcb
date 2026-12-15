from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd_h  = Net("GND_H") # Return for high-side driver

# MOSFET Template
# Corrected: TEMPLATE is a constant, not a keyword argument. 
# The correct way to define a template is Part("lib", "name", TEMPLATE, ...)
MOS_SiC = Part("test", "IMZA65R015M2H", TEMPLATE, footprint="test:IMZA65R015M2H")

# Instantiate MOSFETs
q_high = MOS_SiC()
q_low  = MOS_SiC()

# High-side MOSFET Connections
q_high[1] += vbus_p    # Drain -> VBUS+
q_high[2] += vsw       # Source -> VSW
q_high[3] += gnd_h     # Kelvin Source -> High-side Driver Return
q_high[4] += gate_h    # Gate -> GATE_H

# Low-side MOSFET Connections
q_low[1] += vsw       # Drain -> VSW
q_low[2] += gnd        # Source -> GND
q_low[3] += gnd        # Kelvin Source -> GND (Low-side Driver Return)
q_low[4] += gate_l    # Gate -> GATE_L

# Decoupling Capacitors for high dv/dt loop (8 capacitors)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 4x 1uF capacitors for bulk/mid-frequency
for i in range(4):
    c_bulk = C_0805(value="1uF")
    c_bulk[1] += vbus_p
    c_bulk[2] += gnd

# 4x 100nF capacitors for high-frequency noise
for i in range(4):
    c_hf = C_0805(value="100nF")
    c_hf[1] += vbus_p
    c_hf[2] += gnd

ERC()
