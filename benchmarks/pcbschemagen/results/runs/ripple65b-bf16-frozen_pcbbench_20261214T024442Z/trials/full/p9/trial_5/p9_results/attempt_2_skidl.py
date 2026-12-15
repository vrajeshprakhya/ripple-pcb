from skidl import *

# Nets
vbus_p = Net("VBUS+")     # Positive DC bus (400V)
vsw    = Net("VSW")       # Switching node
gnd    = Net("GND")       # Negative rail
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
ks_h   = Net("KS_H")      # Kelvin source net for high-side MOSFET
ks_l   = Net("KS_L")      # Kelvin source net for low-side MOSFET

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors (1k series)
r_gh = R_0805(value="1k")
r_gl = R_0805(value="1k")

# Kelvin source coupling resistors (10 ohm)
r_ks_h = R_0805(value="10")
r_ks_l = R_0805(value="10")

# High-side MOSFET (IMZA65R015M2H)
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p      # Drain
q1[2] += vsw         # Source
q1[3] += ks_h        # Kelvin Source -> separate net
q1[4] += r_gh[2]     # Gate through gate resistor

# Low-side MOSFET (IMZA65R015M2H)
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw         # Drain
q2[2] += gnd         # Source
q2[3] += ks_l        # Kelvin Source -> separate net
q2[4] += r_gl[2]     # Gate through gate resistor

# Gate drive inputs
gate_h += r_gh[1]
gate_l += r_gl[1]

# Kelvin source coupling back to power source nets
ks_h += r_ks_h[1]
r_ks_h[2] += vsw

ks_l += r_ks_l[1]
r_ks_l[2] += gnd

# Decoupling capacitors: 8x 100nF from VBUS+ to GND
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
