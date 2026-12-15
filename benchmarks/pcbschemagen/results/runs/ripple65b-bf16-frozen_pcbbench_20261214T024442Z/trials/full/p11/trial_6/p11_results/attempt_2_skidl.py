from skidl import *

# ==================== Nets ====================
vbus_p = Net("VBUS+")     # 400V DC bus (input)
gnd    = Net("GND")       # Power ground
vsw    = Net("VSW")       # Switch node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
ks_h   = Net("KS_H")      # High-side Kelvin source return (driver ref)
ks_l   = Net("KS_L")      # Low-side Kelvin source return (driver ref)

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Gate resistors ====================
r1 = R_0805(value="10k")   # High-side gate resistor
r2 = R_0805(value="10k")   # Low-side gate resistor

# ==================== High-side MOSFET (TOLT) ====================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins (9-16) -> VBUS+
q1[9,10,11,12,13,14,15,16] += vbus_p
# Power source pins (1-6) -> VSW (power path)
q1[1,2,3,4,5,6] += vsw
# Kelvin source (7) -> separate KS_H net (driver return reference)
q1[7] += ks_h
# Gate (8) -> gate resistor r1
q1[8] += r1[2]

# ==================== Low-side MOSFET (TOLT) ====================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins (9-16) -> VSW
q2[9,10,11,12,13,14,15,16] += vsw
# Power source pins (1-6) -> GND (power path)
q2[1,2,3,4,5,6] += gnd
# Kelvin source (7) -> separate KS_L net (driver return reference)
q2[7] += ks_l
# Gate (8) -> gate resistor r2
q2[8] += r2[2]

# ==================== Gate drive inputs ====================
gate_h += r1[1]
gate_l += r2[1]

# ==================== Decoupling capacitors (8x 100nF) ====================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
