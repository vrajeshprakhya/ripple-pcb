from skidl import *

# Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors (1k for faster switching)
r_gh = R_0805(value="1k")
r_gl = R_0805(value="1k")

# High-side MOSFET (IMZA65R015M2H)
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p   # Drain
q1[2] += vsw      # Source
q1[3] += vsw      # Kelvin Source (tied to source, no driver)
q1[4] += r_gh[2]  # Gate through resistor

# Low-side MOSFET (IMZA65R015M2H)
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw      # Drain
q2[2] += gnd      # Source
q2[3] += gnd      # Kelvin Source
q2[4] += r_gl[2]  # Gate through resistor

# Connect gate inputs to resistors
gate_h += r_gh[1]
gate_l += r_gl[1]

# Decoupling capacitors: 8x 100nF from VBUS+ to GND
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
