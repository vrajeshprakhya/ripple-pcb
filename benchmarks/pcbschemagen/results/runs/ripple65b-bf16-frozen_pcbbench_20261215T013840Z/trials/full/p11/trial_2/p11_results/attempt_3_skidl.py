from skidl import *

# ==================== Nets ====================
vbus   = Net("VBUS+")     # 400 V input rail
gnd    = Net("GND")       # Power ground
vsw    = Net("VSW")       # Half-bridge output / switch node
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
ks_hs  = Net("KS_HS")     # High-side Kelvin source (dedicated)
ks_ls  = Net("KS_LS")     # Low-side Kelvin source (dedicated)

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Gate resistors (defined first) ====================
gate_h_r = R_0805(value="10k")
gate_l_r = R_0805(value="10k")

# ==================== High-side MOSFET (TOLT) ====================
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[9,10,11,12,13,14,15,16] += vbus          # All drain pins -> VBUS+
qh[1,2,3,4,5,6]            += vsw           # All power source pins -> VSW
qh[7]                      += ks_hs          # Kelvin source -> dedicated net
qh[8]                      += gate_h_r[2]    # Gate -> series resistor

# ==================== Low-side MOSFET (TOLT) ====================
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[9,10,11,12,13,14,15,16] += vsw           # All drain pins -> VSW
ql[1,2,3,4,5,6]            += gnd            # All power source pins -> GND
ql[7]                      += ks_ls          # Kelvin source -> dedicated net
ql[8]                      += gate_l_r[2]    # Gate -> series resistor

# ==================== Gate resistor connections ====================
gate_h   += gate_h_r[1]
gate_l   += gate_l_r[1]

# ==================== VBUS decoupling (>=8 caps) ====================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
