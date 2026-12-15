from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")   # 400 V DC bus input
gate_h = Net("GATE_H")  # High-side gate drive input
gate_l = Net("GATE_L")  # Low-side gate drive input
vsw    = Net("VSW")     # Switch node (half-bridge output)
gnd    = Net("GND")     # Power ground reference

# Dedicated Kelvin-source return nets (driver VS/GND2 reference points)
# These MUST NOT be merged with the power source nets.
ks_h = Net("KS_H")      # High-side Kelvin source (driver return reference)
ks_l = Net("KS_L")      # Low-side Kelvin source (driver return reference)

# ============================================================
# High-side SiC MOSFET (TO-247-4)
#   Pin 1 = Drain, Pin 2 = Source, Pin 3 = Kelvin Source, Pin 4 = Gate
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p   # Drain             -> VBUS+
q1[2] += vsw      # Source (power)    -> VSW
q1[3] += ks_h     # Kelvin Source     -> dedicated KS_H net (driver return)
q1[4] += gate_h   # Gate              -> GATE_H (via series resistor below)

# ============================================================
# Low-side SiC MOSFET (TO-247-4)
# ============================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw      # Drain             -> VSW
q2[2] += gnd      # Source (power)    -> GND
q2[3] += ks_l     # Kelvin Source     -> dedicated KS_L net (driver return)
q2[4] += gate_l   # Gate              -> GATE_L (via series resistor below)

# ============================================================
# Gate series resistors (10 kOhm) - limit gate ringing / dv/dt
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# VBUS decoupling capacitors (8x) for high dv/dt loop
# MKP film 1uF 750V - suitable for 400V bus
# ============================================================
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
for i in range(8):
    c = C_film(value="1uF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
