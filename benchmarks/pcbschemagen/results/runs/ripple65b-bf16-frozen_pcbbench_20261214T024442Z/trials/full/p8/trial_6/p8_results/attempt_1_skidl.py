from skidl import *

# ==================== Nets ====================
vbus_p = Net("VBUS+")     # 400 V DC bus input
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switching phase output

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# ==================== Gate resistors ====================
r_gh = R_0805(value="10")   # GATE_H -> q1 gate
r_gl = R_0805(value="10")   # GATE_L -> q2 gate

# ==================== High-side MOSFET (TO-247-3) ====================
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += r_gh[2]    # Gate  <- series resistor
q1[2] += vbus_p     # Drain -> VBUS+
q1[3] += vsw        # Source -> VSW

# ==================== Low-side MOSFET (TO-247-3) ====================
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += r_gl[2]    # Gate  <- series resistor
q2[2] += vsw        # Drain -> VSW
q2[3] += gnd        # Source -> GND

# ==================== Gate drive inputs ====================
gate_h += r_gh[1]
gate_l += r_gl[1]

# ==================== VBUS decoupling (>=8 caps for high dv/dt) ====================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

# ==================== VBUS bulk capacitance ====================
for i in range(2):
    cb = C_film(value="1uF")
    cb[1] += vbus_p
    cb[2] += gnd

ERC()
