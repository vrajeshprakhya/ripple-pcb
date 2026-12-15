from skidl import *

# =========================================================
# Nets
# =========================================================
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Kelvin-source reference nets (driver return paths).
# These are electrically at the same potential as the power
# source pins, but are modelled as separate nets because the
# driver return current must flow through the KS pin, NOT the
# power source pad.
vsw_ks = Net("VSW_KS")
gnd_ks = Net("GND_KS")

# =========================================================
# Templates
# =========================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# =========================================================
# Gate series resistors (driver output -> gate)
# =========================================================
r_gh = R_0805(value="1k")
r_gl = R_0805(value="1k")

gate_h += r_gh[1]
gate_l += r_gl[1]

# =========================================================
# Gate pull-down resistors (gate -> GND)
# =========================================================
r_gh_pd = R_0805(value="10k")
r_gl_pd = R_0805(value="10k")

# =========================================================
# High-side SiC MOSFET (TO-247-4)
#   Pin 1 = Drain, Pin 2 = Source, Pin 3 = Kelvin Source, Pin 4 = Gate
# =========================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus          # Drain -> VBUS+
q1[2] += vsw           # Source -> VSW (power path)
q1[3] += vsw_ks        # Kelvin Source -> driver return net (high-side)
q1[4] += r_gh[2]       # Gate <- series resistor

# =========================================================
# Low-side SiC MOSFET (TO-247-4)
# =========================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw           # Drain -> VSW
q2[2] += gnd           # Source -> GND (power path)
q2[3] += gnd_ks        # Kelvin Source -> driver return net (low-side)
q2[4] += r_gl[2]       # Gate <- series resistor

# =========================================================
# Kelvin reference nets are tied to the corresponding power
# rails so the driver return has a defined reference potential
# =========================================================
vsw_ks += vsw
gnd_ks += gnd

# =========================================================
# Gate pull-down connections
# =========================================================
q1[4] += r_gh_pd[1]
r_gh_pd[2] += gnd

q2[4] += r_gl_pd[1]
r_gl_pd[2] += gnd

# =========================================================
# VBUS decoupling capacitors (>= 8 required for high dv/dt loop)
# =========================================================
for i in range(10):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
