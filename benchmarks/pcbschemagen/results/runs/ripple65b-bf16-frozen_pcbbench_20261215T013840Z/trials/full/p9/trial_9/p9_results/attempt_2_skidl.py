from skidl import *

# Define nets
vbus_p = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# Dedicated Kelvin Source nets (separate from power source nets)
vsw_ks = Net("VSW_KS")   # High-side Kelvin source return (normally to gate driver GND2)
gnd_ks = Net("GND_KS")   # Low-side Kelvin source return (normally to gate driver GND2)

# High-side SiC MOSFET (TO-247-4)
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p   # Drain
q1[2] += vsw      # Source (power path)
q1[3] += vsw_ks   # Kelvin Source (separate low-inductance return net)
q1[4] += gate_h   # Gate

# Low-side SiC MOSFET (TO-247-4)
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw      # Drain
q2[2] += gnd      # Source (power path)
q2[3] += gnd_ks   # Kelvin Source (separate low-inductance return net)
q2[4] += gate_l   # Gate

# Decoupling capacitors on VBUS+ (8 x 100nF for high dv/dt loop)
for i in range(8):
    c = Part("test", "C", value="100nF", footprint="test:C_0805")
    c[1] += vbus_p
    c[2] += gnd

ERC()
