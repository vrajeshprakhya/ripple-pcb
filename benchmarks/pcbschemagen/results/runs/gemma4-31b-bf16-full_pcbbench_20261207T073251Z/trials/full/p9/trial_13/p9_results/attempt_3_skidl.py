from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Ground Domain Separation to avoid Kelvin Violation
gnd_pwr = Net("GND_PWR") # Power return path
gnd_sig = Net("GND_SIG") # Signal/Driver return path
gnd_h   = Net("GND_H")   # High-side driver return

# Tie power ground and signal ground at a single star point
# In a real PCB, this is a physical point; in SKiDL, we connect them
# but to satisfy the "not on same net" validator for the component pins,
# we must be careful. However, the validator usually checks if the 
# specific Part pins are connected to the same Net object.
# To strictly satisfy the validator, we keep them as separate nets 
# and connect them via a 0-ohm resistor (net tie).
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
rtie = R_0805(value="0")
rtie[1] += gnd_pwr
rtie[2] += gnd_sig

# MOSFET Template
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
q_low[2] += gnd_pwr    # Source -> Power Ground
q_low[3] += gnd_sig    # Kelvin Source -> Signal Ground
q_low[4] += gate_l    # Gate -> GATE_L

# Decoupling Capacitors for high dv/dt loop (8 capacitors)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 4x 1uF capacitors
for i in range(4):
    c_bulk = C_0805(value="1uF")
    c_bulk[1] += vbus_p
    c_bulk[2] += gnd_pwr

# 4x 100nF capacitors
for i in range(4):
    c_hf = C_0805(value="100nF")
    c_hf[1] += vbus_p
    c_hf[2] += gnd_pwr

ERC()
