from skidl import *

# ---------------- Nets ----------------
vbus   = Net("VBUS+")     # 400 V input bus
vsw    = Net("VSW")       # 400 V switching node (output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- High-side SiC MOSFET (TO-247-4) ----------------
# IMZA65R015M2H pinout: 1=D, 2=S, 3=KS, 4=G
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus      # Drain -> VBUS+
q1[2] += vsw       # Source -> VSW
q1[3] += vsw       # Kelvin Source -> VSW (driver return would land here)
q1[4] += gate_h    # Gate -> GATE_H (through resistor below)

# ---------------- Low-side SiC MOSFET (TO-247-4) ----------------
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw       # Drain -> VSW
q2[2] += gnd       # Source -> GND
q2[3] += gnd       # Kelvin Source -> GND (driver return would land here)
q2[4] += gate_l    # Gate -> GATE_L (through resistor below)

# ---------------- Gate resistors ----------------
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += q1[4]
gate_l += rg_l[1]
rg_l[2] += q2[4]

# ---------------- VBUS high-dv/dt decoupling (>= 8 caps) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
