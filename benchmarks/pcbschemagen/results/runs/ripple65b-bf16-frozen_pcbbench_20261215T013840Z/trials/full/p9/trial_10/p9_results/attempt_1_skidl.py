from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p = Net("VBUS+")       # 400 V DC bus (positive)
gate_h = Net("GATE_H")      # High-side gate drive input
gate_l = Net("GATE_L")      # Low-side gate drive input
vsw    = Net("VSW")         # Switch node (half-bridge output)
gnd    = Net("GND")         # Power ground

ks_h   = Net("KS_H")        # Kelvin source, high-side (driver return point)
ks_l   = Net("KS_L")        # Kelvin source, low-side  (driver return point)

# ------------------------------------------------------------------
# High-side SiC MOSFET (TO-247-4)
#   pin1 = Drain, pin2 = Source, pin3 = Kelvin Source, pin4 = Gate
# ------------------------------------------------------------------
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p             # Drain -> VBUS+
q1[2] += vsw                # Source -> VSW (switch node)
q1[3] += ks_h               # Kelvin Source -> dedicated return net
q1[4] += Net("GATE_H_DRV")  # Gate -> driven through series resistor below

# ------------------------------------------------------------------
# Low-side SiC MOSFET (TO-247-4)
# ------------------------------------------------------------------
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw                # Drain -> VSW (switch node)
q2[2] += gnd                # Source -> GND
q2[3] += ks_l               # Kelvin Source -> dedicated return net
q2[4] += Net("GATE_L_DRV")  # Gate -> driven through series resistor below

# ------------------------------------------------------------------
# Series gate resistors (GATE_H/GATE_L -> MOSFET gates)
# ------------------------------------------------------------------
r_gh = Part("test", "R", value="10k", footprint="test:R_0805")
gate_h += r_gh[1]
r_gh[2] += q1[4]

r_gl = Part("test", "R", value="10k", footprint="test:R_0805")
gate_l += r_gl[1]
r_gl[2] += q2[4]

# ------------------------------------------------------------------
# Gate-to-Kelvin-Source pull-down resistors (MOSFET stays OFF if gate floats)
#   Terminated to KS (Kelvin) pin, NOT the power source pin.
# ------------------------------------------------------------------
r_gd1 = Part("test", "R", value="10k", footprint="test:R_0805")
q1[4] += r_gd1[1]
r_gd1[2] += ks_h

r_gd2 = Part("test", "R", value="10k", footprint="test:R_0805")
q2[4] += r_gd2[1]
r_gd2[2] += ks_l

# ------------------------------------------------------------------
# High-dv/dt decoupling: >= 8 x 100 nF on the VBUS+ net
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
