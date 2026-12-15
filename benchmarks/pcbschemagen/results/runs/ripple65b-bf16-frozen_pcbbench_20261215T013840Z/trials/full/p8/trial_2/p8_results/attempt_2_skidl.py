from skidl import *

# ---------- Nets ----------
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- High-side MOSFET (IMW65R015M2H, TO-247-3) ----------
# Pin 1 = Gate, Pin 2 = Drain, Pin 3 = Source
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += gate_h          # Gate driven by GATE_H (via RG1 below)
q1[2] += vbus            # Drain to +400 V rail
q1[3] += vsw             # Source to switching node

# ---------- Low-side MOSFET (IMW65R015M2H, TO-247-3) ----------
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += gate_l          # Gate driven by GATE_L (via RG2 below)
q2[2] += vsw             # Drain to switching node
q2[3] += gnd             # Source to ground

# ---------- Gate series resistors ----------
rg1 = R_0805(value="10k")
rg1[1] += gate_h
rg1[2] += q1[1]

rg2 = R_0805(value="10k")
rg2[1] += gate_l
rg2[2] += q2[1]

# ---------- Gate pull-down resistors ----------
rpd1 = R_0805(value="10k")
rpd1[1] += q1[1]
rpd1[2] += gnd

rpd2 = R_0805(value="10k")
rpd2[1] += q2[1]
rpd2[2] += gnd

# ---------- High dv/dt loop decoupling (8 x 100 nF across VBUS+/GND) ----------
c1 = C_0805(value="100nF"); c1[1] += vbus; c1[2] += gnd
c2 = C_0805(value="100nF"); c2[1] += vbus; c2[2] += gnd
c3 = C_0805(value="100nF"); c3[1] += vbus; c3[2] += gnd
c4 = C_0805(value="100nF"); c4[1] += vbus; c4[2] += gnd
c5 = C_0805(value="100nF"); c5[1] += vbus; c5[2] += gnd
c6 = C_0805(value="100nF"); c6[1] += vbus; c6[2] += gnd
c7 = C_0805(value="100nF"); c7[1] += vbus; c7[2] += gnd
c8 = C_0805(value="100nF"); c8[1] += vbus; c8[2] += gnd

# ---------- Bulk decoupling (2 x 10 uF) ----------
c9  = C_0805(value="10uF"); c9[1]  += vbus; c9[2]  += gnd
c10 = C_0805(value="10uF"); c10[1] += vbus; c10[2] += gnd

ERC()
