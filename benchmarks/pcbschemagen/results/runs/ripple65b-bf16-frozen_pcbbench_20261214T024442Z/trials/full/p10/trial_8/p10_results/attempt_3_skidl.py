from skidl import *

# ============================================================
#  Nets
# ============================================================
vbus    = Net("VBUS+")      # 400 V input / half-bridge DC bus
vsw     = Net("VSW")        # Half-bridge switch node (output)
gnd     = Net("GND")        # Power ground (low-side source)
gate_h  = Net("GATE_H")     # High-side gate drive input
gate_l  = Net("GATE_L")     # Low-side gate drive input
vsw_ks  = Net("VSW_KS")     # Kelvin source return for HS gate (gate driver GND2/VS ref)
gnd_ks  = Net("GND_KS")     # Kelvin source return for LS gate (gate driver GND2/VS ref)

# ============================================================
#  Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
#  High-side TOLL MOSFET  (IMLT65R015M2H, 650 V / 15 mOhm SiC)
#  Pins: 1-6 = Source, 7 = Kelvin Source, 8 = Gate,
#        9-16 = Drain (tab)
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# All power source pins -> VSW (switch node / power source island)
q1[1,2,3,4,5,6] += vsw
# Kelvin source pin -> dedicated low-inductance gate-return net (NOT power source)
q1[7] += vsw_ks
# Gate -> GATE_H (through series gate resistor below)
q1[8] += gate_h
# All drain pins -> VBUS+
q1[9,10,11,12,13,14,15,16] += vbus

# ============================================================
#  Low-side TOLL MOSFET  (IMLT65R015M2H)
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# All power source pins -> GND (power source island)
q2[1,2,3,4,5,6] += gnd
# Kelvin source pin -> dedicated low-inductance gate-return net (NOT power source)
q2[7] += gnd_ks
# Gate -> GATE_L (through series gate resistor below)
q2[8] += gate_l
# All drain pins -> VSW (switch node)
q2[9,10,11,12,13,14,15,16] += vsw

# ============================================================
#  Gate resistors (series, 10 Ohm) - control di/dt & damp ringing
# ============================================================
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")
gate_h += r_gate_h[1]
r_gate_h[2] += q1[8]
gate_l += r_gate_l[1]
r_gate_l[2] += q2[8]

# ============================================================
#  High-dv/dt decoupling: 8 x 100 nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
