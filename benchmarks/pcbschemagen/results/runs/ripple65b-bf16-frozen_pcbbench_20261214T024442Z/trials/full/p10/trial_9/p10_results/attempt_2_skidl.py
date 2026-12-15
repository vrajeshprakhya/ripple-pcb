from skidl import *

# ============================================================
# Nets
# ============================================================
vbus    = Net("VBUS+")      # 400 V input rail
vsw     = Net("VSW")        # Half-bridge switch node (output)
gnd     = Net("GND")        # Power ground
gate_h  = Net("GATE_H")     # High-side gate drive input
gate_l  = Net("GATE_L")     # Low-side gate drive input

# Kelvin reference return nets (driver GND2/VS reference points).
# These MUST be separate from the power source nets.
kelvin_hs = Net("KELVIN_HS")   # High-side driver return reference
kelvin_ls = Net("KELVIN_LS")   # Low-side driver return reference

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series between gate drive input and MOSFET gate)
# ============================================================
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

# ============================================================
# High-side MOSFET: TOLL 650V SiC, Kelvin source
#   pin 1       = Gate
#   pin 2       = Kelvin Source -> dedicated KELVIN_HS net
#   pins 3-9    = Source -> VSW (power)
#   pins 10-12  = Drain -> VBUS+
# ============================================================
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1] += r_gh[2]                    # Gate <- series resistor
q1[2] += kelvin_hs                  # Kelvin Source -> KELVIN_HS (separate net)
q1[3, 4, 5, 6, 7, 8, 9] += vsw      # All power source pins -> VSW
q1[10, 11, 12] += vbus              # All drain pins -> VBUS+

# ============================================================
# Low-side MOSFET: TOLL 650V SiC, Kelvin source
# ============================================================
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1] += r_gl[2]                    # Gate <- series resistor
q2[2] += kelvin_ls                  # Kelvin Source -> KELVIN_LS (separate net)
q2[3, 4, 5, 6, 7, 8, 9] += gnd      # All power source pins -> GND
q2[10, 11, 12] += vsw               # All drain pins -> VSW

# ============================================================
# Gate drive inputs
# ============================================================
gate_h += r_gh[1]                   # GATE_H -> high-side gate resistor
gate_l += r_gl[1]                   # GATE_L -> low-side gate resistor

# ============================================================
# VBUS high-dv/dt decoupling: 8 x 100nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
