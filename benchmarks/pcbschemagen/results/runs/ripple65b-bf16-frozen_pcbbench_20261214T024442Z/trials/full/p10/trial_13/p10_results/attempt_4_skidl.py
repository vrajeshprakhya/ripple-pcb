from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 400 V input rail
vsw    = Net("VSW")       # Half-bridge output (switch node)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ------------------------------------------------------------------
# TOLL MOSFET template (IMT65R033M2H: 12-pin TOLL, 650V, 33mohm SiC)
#   Pin 1  : Gate
#   Pin 2  : Kelvin Source (KS)
#   Pins 3-9  : Source (S)
#   Pins 10-12: Drain (D, tab)
# ------------------------------------------------------------------
MOS_TOLL = Part("test", "IMT65R033M2H", TEMPLATE,
                footprint="test:IMT65R033M2H")

# ------------------------------------------------------------------
# High-side MOSFET (Q1): VBUS+ -> Drain, Source -> VSW
# ------------------------------------------------------------------
q1 = MOS_TOLL()
q1[1] += gate_h                       # Gate
q1[2] += vsw                          # Kelvin Source
q1[3, 4, 5, 6, 7, 8, 9] += vsw         # All Source pins tied together
q1[10, 11, 12] += vbus_p              # All Drain pins tied together

# ------------------------------------------------------------------
# Low-side MOSFET (Q2): VSW -> Drain, Source -> GND
# ------------------------------------------------------------------
q2 = MOS_TOLL()
q2[1] += gate_l                       # Gate
q2[2] += gnd                          # Kelvin Source
q2[3, 4, 5, 6, 7, 8, 9] += gnd         # All Source pins tied together
q2[10, 11, 12] += vsw                 # All Drain pins tied together

# ------------------------------------------------------------------
# Gate resistors (series, 10 ohm) - EMI / gate ringing control
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[1]

gate_l += r_gl[1]
r_gl[2] += q2[1]

# ------------------------------------------------------------------
# Decoupling capacitors on VBUS+ for the high dv/dt loop
# (>= 8 required; 10 placed for margin)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

for i in range(10):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
