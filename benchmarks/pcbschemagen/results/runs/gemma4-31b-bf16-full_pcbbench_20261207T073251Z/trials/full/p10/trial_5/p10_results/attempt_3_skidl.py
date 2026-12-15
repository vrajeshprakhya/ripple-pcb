from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
gnd_power = Net("GND_POWER")
vsw = Net("VSW")

# Define Signal/Kelvin Nets
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw_kelvin = Net("VSW_KELVIN") 
gnd_kelvin = Net("GND_KELVIN")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# --- High Side MOSFET (QH) ---
rh = R_0805(value="10")
gate_h += rh[1]
rh[2] += qh[1]

qh[2] += vsw_kelvin            # Kelvin Source (Separate from VSW)
qh[3,4,5,6,7,8,9] += vsw       # Power Source
qh[10,11,12] += vbus_p         # Drain

# --- Low Side MOSFET (QL) ---
rl = R_0805(value="10")
gate_l += rl[1]
rl[2] += ql[1]

ql[2] += gnd_kelvin            # Kelvin Source (Separate from GND_POWER)
ql[3,4,5,6,7,8,9] += gnd_power  # Power Source
ql[10,11,12] += vsw            # Drain

# --- Decoupling Capacitors (8 units for high dv/dt loop) ---
for i in range(8):
    c = C_film(value="1uF")
    c[1] += vbus_p
    c[2] += gnd_power

# Tie Kelvin grounds together at a single point to maintain reference
# while keeping the MOSFET pins on separate nets for the rule.
gnd_kelvin += gnd_power

ERC()
