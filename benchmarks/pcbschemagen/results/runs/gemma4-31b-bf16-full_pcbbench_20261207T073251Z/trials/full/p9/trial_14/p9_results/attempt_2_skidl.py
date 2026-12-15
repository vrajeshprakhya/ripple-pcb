from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_H") # High-side Kelvin Source return

# Templates
MOSFET_T = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H", TEMPLATE=True)
C_FILM_T = Part("test", "C_film", footprint="test:C_film", TEMPLATE=True)
R_0805_T = Part("test", "R", footprint="test:R_0805", TEMPLATE=True)

# Instantiate MOSFETs
q_high = MOSFET_T()
q_low = MOSFET_T()

# High-Side Connections
q_high[1] += vbus_p    # Pin 1: Drain
q_high[2] += vsw       # Pin 2: Source
q_high[3] += ks_h      # Pin 3: Kelvin Source
q_high[4] += gate_h    # Pin 4: Gate

# Low-Side Connections
q_low[1] += vsw        # Pin 1: Drain
q_low[2] += gnd        # Pin 2: Source
q_low[3] += gnd        # Pin 3: Kelvin Source
q_low[4] += gate_l    # Pin 4: Gate

# High dv/dt Decoupling Bank (8 capacitors)
for i in range(8):
    c_dec = C_FILM_T(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

# Gate resistors to prevent floating pins and dampen ringing
rg_h = R_0805_T(value="10")
rg_l = R_0805_T(value="10")

# Connect High-side gate resistor
# Note: gate_h net now connects to resistor, resistor to MOSFET
# To keep the net names clean, we redefine the connection:
# We remove the direct connection to q_high[4] and insert the resistor
q_high[4] -= gate_h
gate_h += rg_h[1]
rg_h[2] += q_high[4]

# Connect Low-side gate resistor
q_low[4] -= gate_l
gate_l += rg_l[1]
rg_l[2] += q_low[4]

ERC()
