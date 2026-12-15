from skidl import *

# ============================================================
# Nets (power rails, inputs, outputs)
# ============================================================
vbus_p = Net("VBUS+")     # 400 V input bus
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node (output)
gnd    = Net("GND")       # Power ground

# ============================================================
# Gate resistors (series gate drive, 10 ohm E24)
# ============================================================
r_gh = Part("test", "R", value="10", footprint="test:R_0805")
r_gl = Part("test", "R", value="10", footprint="test:R_0805")

# ============================================================
# SiC MOSFETs - TO-247-4 (IMZA65R015M2H)
#   Pin 1 = Drain, Pin 2 = Source, Pin 3 = Kelvin Source, Pin 4 = Gate
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # High-side
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # Low-side

# ---- High-side MOSFET ----
q1[1] += vbus_p      # Drain -> VBUS+
q1[2] += vsw         # Source -> VSW
q1[3] += vsw         # Kelvin Source -> tied to source net (no driver return here)
q1[4] += r_gh[2]     # Gate -> series gate resistor

# ---- Low-side MOSFET ----
q2[1] += vsw         # Drain -> VSW
q2[2] += gnd         # Source -> GND
q2[3] += gnd         # Kelvin Source -> tied to source net
q2[4] += r_gl[2]     # Gate -> series gate resistor

# ---- External gate drive inputs ----
gate_h += r_gh[1]    # GATE_H -> gate resistor -> HS gate
gate_l += r_gl[1]    # GATE_L -> gate resistor -> LS gate

# ============================================================
# VBUS high-dv/dt decoupling: 8 x 100 nF from VBUS+ to GND
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
