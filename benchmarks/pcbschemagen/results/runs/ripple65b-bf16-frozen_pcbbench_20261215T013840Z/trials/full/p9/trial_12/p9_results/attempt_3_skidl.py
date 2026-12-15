from skidl import *

# ----------------------------------------------------------------------
# Nets
# ----------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 400V DC bus input
vsw    = Net("VSW")       # Switch node (output), power source path
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
pgnd   = Net("PGND")      # Power ground

# Dedicated Kelvin-source return nets (gate driver return points).
# These are electrically at the MOSFET source potential but are kept
# on separate nets so the low-inductance bond-wire return is not
# merged with the high-current power source pad.
ks_hs = Net("KS_HS")      # High-side Kelvin source return
ks_ls = Net("KS_LS")      # Low-side Kelvin source return

# ----------------------------------------------------------------------
# High-side SiC MOSFET (TO-247-4): Drain -> VBUS+, Source -> VSW
# Kelvin Source (pin 3) returns to its own low-inductance net KS_HS.
# ----------------------------------------------------------------------
u1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
u1[1] += vbus_p    # Drain
u1[2] += vsw       # Source (power path to switch node)
u1[3] += ks_hs     # Kelvin Source (pin 3) -> dedicated return net
u1[4] += gate_h    # Gate

# ----------------------------------------------------------------------
# Low-side SiC MOSFET (TO-247-4): Drain -> VSW, Source -> PGND
# Kelvin Source (pin 3) returns to its own low-inductance net KS_LS.
# ----------------------------------------------------------------------
u2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
u2[1] += vsw       # Drain
u2[2] += pgnd      # Source (power path to ground)
u2[3] += ks_ls     # Kelvin Source (pin 3) -> dedicated return net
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
