from skidl import *

# ==================== Nets ====================
vbus_p  = Net("VBUS+")     # 400 V input bus
vsw     = Net("VSW")       # Half-bridge switch node (power path)
vsw_ks  = Net("VSW_KS")    # High-side Kelvin source (low-inductance return)
gnd     = Net("GND")       # Power ground
gnd_ks  = Net("GND_KS")    # Low-side Kelvin source (low-inductance return)
gate_h  = Net("GATE_H")    # High-side gate drive input
gate_l  = Net("GATE_L")    # Low-side gate drive input

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Gate resistors ====================
# Series gate resistors (10 ohm) to limit gate di/dt and ringing
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")
gate_h += r_gh[1]
gate_l += r_gl[1]

# ==================== High-side MOSFET (TOLT) ====================
# IMLT65R015M2H pinout: 1-6 = Source, 7 = Kelvin Source, 8 = Gate, 9-16 = Drain
q_hi = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_hi[9,10,11,12,13,14,15,16] += vbus_p   # Drain pins -> VBUS+
q_hi[1,2,3,4,5,6]            += vsw       # Power Source pins -> VSW
q_hi[7]                      += vsw_ks    # Kelvin Source -> separate low-inductance net
q_hi[8]                      += r_gh[2]   # Gate through series resistor

# ==================== Low-side MOSFET (TOLT) ====================
q_lo = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_lo[9,10,11,12,13,14,15,16] += vsw       # Drain pins -> VSW
q_lo[1,2,3,4,5,6]            += gnd       # Power Source pins -> GND
q_lo[7]                      += gnd_ks    # Kelvin Source -> separate low-inductance net
q_lo[8]                      += r_gl[2]   # Gate through series resistor

# ==================== VBUS decoupling (8x 100nF) ====================
# High dv/dt loop requires >= 8 decoupling capacitors on VBUS+
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
