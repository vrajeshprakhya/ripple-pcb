from skidl import *

# ============================================================
# Nets (interface + internal)
# ============================================================
vbus_p = Net("VBUS+")     # 400 V input bus (high-side drain)
gnd    = Net("GND")       # Power ground (low-side source)
vsw    = Net("VSW")       # Switching phase output
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side MOSFET: TO-247-3 650V SiC (IMW65R015M2H)
#   Pin 1 = Gate, Pin 2 = Drain, Pin 3 = Source
# ============================================================
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qh[1] += gate_h     # Gate  -> GATE_H
qh[2] += vbus_p     # Drain -> VBUS+
qh[3] += vsw        # Source -> VSW

# ============================================================
# Low-side MOSFET: TO-247-3 650V SiC (IMW65R015M2H)
#   Pin 1 = Gate, Pin 2 = Drain, Pin 3 = Source
# ============================================================
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql[1] += gate_l     # Gate  -> GATE_L
ql[2] += vsw        # Drain -> VSW
ql[3] += gnd        # Source -> GND

# ============================================================
# Gate resistors (series with each gate, 10 ohm)
# ============================================================
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h += rg_h[1]
rg_h[2] += qh[1]

gate_l += rg_l[1]
rg_l[2] += ql[1]

# ============================================================
# VBUS high-dv/dt decoupling: 8x 100nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
