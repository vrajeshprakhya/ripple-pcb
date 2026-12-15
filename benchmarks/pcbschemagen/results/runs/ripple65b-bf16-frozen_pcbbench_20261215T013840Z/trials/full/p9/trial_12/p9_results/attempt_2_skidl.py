from skidl import *

# ----------------------------------------------------------------------
# Nets
# ----------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 400V DC bus input
vsw    = Net("VSW")       # Switch node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
pgnd   = Net("PGND")      # Power ground

# ----------------------------------------------------------------------
# High-side SiC MOSFET (TO-247-4): Drain -> VBUS+, Source -> VSW
# Kelvin Source (pin 3) returns to the switch node, separate from the
# power source pad to give the driver a low-inductance return path.
# ----------------------------------------------------------------------
u1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
u1[1] += vbus_p    # Drain
u1[2] += vsw       # Source (power)
u1[3] += vsw       # Kelvin Source (pin 3)
u1[4] += gate_h    # Gate

# ----------------------------------------------------------------------
# Low-side SiC MOSFET (TO-247-4): Drain -> VSW, Source -> PGND
# Kelvin Source (pin 3) returns to PGND, separate from the power source.
# ----------------------------------------------------------------------
u2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
u2[1] += vsw       # Drain
u2[2] += pgnd      # Source (power)
u2[3] += pgnd      # Kelvin Source (pin 3)
u2[4] += gate_l    # Gate

# ----------------------------------------------------------------------
# High dv/dt decoupling: 8 x 100nF between VBUS+ and PGND
# Placed close to the MOSFETs to minimize loop inductance.
# ----------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += pgnd

ERC()
