from skidl import *

# Define nets
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs (TO-247-4 SiC)
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # High-side
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # Low-side

# High-side MOSFET connections
q1[1] += vbus          # Drain
q1[2] += vsw           # Source
q1[3] += vsw           # Kelvin Source (to switch node)
q1[4] += gate_h        # Gate (through resistor below)

# Low-side MOSFET connections
q2[1] += vsw           # Drain
q2[2] += gnd           # Source
q2[3] += gnd           # Kelvin Source (to ground)
q2[4] += gate_l        # Gate (through resistor below)

# Gate resistors (10 ohm series)
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")
gate_h += r_gh[1]
r_gh[2] += q1[4]
gate_l += r_gl[1]
r_gl[2] += q2[4]

# Decoupling capacitors: 8x 100nF from VBUS+ to GND
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
