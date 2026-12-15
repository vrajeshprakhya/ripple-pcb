from skidl import *

# ----------------------------------------------------------------------
# Nets
# ----------------------------------------------------------------------
vbus   = Net("VBUS+")     # 400 V DC bus (input)
vsw    = Net("VSW")       # Switch node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# ----------------------------------------------------------------------
# Templates
# ----------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ----------------------------------------------------------------------
# High-side SiC MOSFET (TO-247-4, IMZA65R015M2H)
#   Pin 1 = Drain, Pin 2 = Source, Pin 3 = Kelvin Source, Pin 4 = Gate
# ----------------------------------------------------------------------
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus     # Drain  -> VBUS+
q1[2] += vsw      # Source -> VSW
q1[3] += vsw      # Kelvin Source -> VSW (low-inductance driver return)
q1[4] += gate_h   # Gate   -> GATE_H

# ----------------------------------------------------------------------
# Low-side SiC MOSFET (TO-247-4, IMZA65R015M2H)
# ----------------------------------------------------------------------
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw      # Drain  -> VSW
q2[2] += gnd      # Source -> GND
q2[3] += gnd      # Kelvin Source -> GND
q2[4] += gate_l   # Gate   -> GATE_L

# ----------------------------------------------------------------------
# Gate series resistors (10 ohm)
# ----------------------------------------------------------------------
r_hs = R_0805(value="10")
gate_h += r_hs[1]
r_hs[2] += q1[4]

r_ls = R_0805(value="10")
gate_l += r_ls[1]
r_ls[2] += q2[4]

# ----------------------------------------------------------------------
# Gate pull-down resistors (10k) - safe default off state
# ----------------------------------------------------------------------
r_pd_hs = R_0805(value="10k")
q1[4] += r_pd_hs[1]
r_pd_hs[2] += gnd

r_pd_ls = R_0805(value="10k")
q2[4] += r_pd_ls[1]
r_pd_ls[2] += gnd

# ----------------------------------------------------------------------
# High dv/dt decoupling: 8 x 100nF across VBUS+ and GND
# ----------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
