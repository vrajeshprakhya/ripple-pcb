from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin Source return nets (feed gate driver return / VS / GND2)
# Kept electrically separate from the power source path.
ks_top = Net("VS_H")   # Kelvin source return of high-side switch -> driver GND2
ks_bot = Net("VS_L")   # Kelvin source return of low-side switch  -> driver GND2

# ============================================================
# MOSFET template (TO-247-4 SiC MOSFET, 650V / 15mohm)
# Pins: 1=D(Drain)  2=S(Source)  3=KS(Kelvin Source)  4=G(Gate)
# ============================================================
MOSFET = Part("test", "IMZA65R015M2H", TEMPLATE, footprint="test:IMZA65R015M2H")

# ============================================================
# High-side MOSFET Q1 : VBUS+ -> Drain, Source -> VSW
# ============================================================
q1 = MOSFET()
q1[1] += vbus    # Drain         -> VBUS+
q1[2] += vsw     # Source (power)-> VSW
q1[3] += ks_top  # Kelvin Source -> dedicated return net (NOT VSW)
q1[4] += gate_h  # Gate          -> GATE_H

# ============================================================
# Low-side MOSFET Q2 : VSW -> Drain, Source -> GND
# ============================================================
q2 = MOSFET()
q2[1] += vsw     # Drain         -> VSW
q2[2] += gnd     # Source (power)-> GND
q2[3] += ks_bot  # Kelvin Source -> dedicated return net (NOT GND)
q2[4] += gate_l  # Gate          -> GATE_L

# ============================================================
# Decoupling capacitors for high dv/dt loop
# 8x 100nF across VBUS+ and GND (low ESL commutation loop)
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

decoupling_caps = []
for i in range(8):
    c = C_0805(value="100nF")
    decoupling_caps.append(c)
    c[1] += vbus
    c[2] += gnd

ERC()
