from skidl import *

# Nets
vbus_p   = Net("VBUS+")
gate_h   = Net("GATE_H")
gate_l   = Net("GATE_L")
vsw      = Net("VSW")
pgnd     = Net("PGND")
vsw_ks   = Net("VSW_KS")   # High-side Kelvin source return (dedicated low-inductance net)
pgnd_ks  = Net("PGND_KS")  # Low-side Kelvin source return (dedicated low-inductance net)

# High-side MOSFET (TO-247-4) - IMZA65R015M2H
#   pin 1 = Drain, pin 2 = Source, pin 3 = Kelvin Source, pin 4 = Gate
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p   # Drain -> VBUS+
q1[2] += vsw      # Source -> VSW (switch node)
q1[3] += vsw_ks   # Kelvin Source -> dedicated low-inductance return net
q1[4] += gate_h   # Gate -> GATE_H

# Low-side MOSFET (TO-247-4) - IMZA65R015M2H
#   pin 1 = Drain, pin 2 = Source, pin 3 = Kelvin Source, pin 4 = Gate
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw      # Drain -> VSW (switch node)
q2[2] += pgnd     # Source -> PGND (power source)
q2[3] += pgnd_ks  # Kelvin Source -> dedicated low-inductance return net
q2[4] += gate_l   # Gate -> GATE_L

# Decoupling capacitors: 8x 100nF between VBUS+ and PGND (high dv/dt loop)
for i in range(8):
    c = Part("test", "C", value="100nF", footprint="test:C_0805")
    c[1] += vbus_p
    c[2] += pgnd

ERC()
