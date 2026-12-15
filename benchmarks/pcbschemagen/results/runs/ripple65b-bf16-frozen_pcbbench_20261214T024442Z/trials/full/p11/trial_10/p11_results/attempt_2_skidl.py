from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V input rail
vsw    = Net("VSW")       # Switch node (half-bridge output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# Kelvin source return nets (SEPARATE from power source nets)
vsw_ks = Net("VSW_KS")    # HS Kelvin source return (driver GND2/VS)
gnd_ks = Net("GND_KS")    # LS Kelvin source return (driver GND2/VS)

# ============================================================
# High-side MOSFET: TOLT top-side-cooled 650V SiC
# Pins: 1-6 = Source, 7 = Kelvin Source, 8 = Gate, 9-16 = Drain (tab)
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus_p     # Drain (tab) -> VBUS+
q1[1,2,3,4,5,6]            += vsw        # Power source pins -> VSW
q1[7]                      += vsw_ks     # Kelvin source -> dedicated Kelvin net
q1[8]                      += gate_h     # Gate -> GATE_H

# ============================================================
# Low-side MOSFET: same TOLT device
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw        # Drain (tab) -> VSW
q2[1,2,3,4,5,6]            += gnd        # Power source pins -> GND
q2[7]                      += gnd_ks     # Kelvin source -> dedicated Kelvin net
q2[8]                      += gate_l     # Gate -> GATE_L

# ============================================================
# Gate resistors (series, 10 ohm) - EMI / ringing control
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[8]

gate_l += r_gl[1]
r_gl[2] += q2[8]

# ============================================================
# VBUS decoupling: 8 x 100 nF ceramic caps (high dv/dt loop)
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
