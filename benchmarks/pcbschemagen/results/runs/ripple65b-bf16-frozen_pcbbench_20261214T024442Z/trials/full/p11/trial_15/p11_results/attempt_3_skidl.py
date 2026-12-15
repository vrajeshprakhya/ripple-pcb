from skidl import *

# ----- Nets -----
vbus        = Net("VBUS+")
vsw         = Net("VSW")
gnd         = Net("GND")
gate_h      = Net("GATE_H")
gate_l      = Net("GATE_L")
ks_h        = Net("KS_H")    # High-side Kelvin source return (driver VS/HB ref)
ks_l        = Net("KS_L")    # Low-side Kelvin source return (driver GND2 ref)

# ----- MOSFETs (TOLT 650V SiC) -----
# Pin map: 1-6 = Source, 7 = Kelvin Source, 8 = Gate, 9-16 = Drain
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # High-side
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # Low-side

# High-side: Drain -> VBUS+, power Source -> VSW, KS -> separate KS_H net
q1[9,10,11,12,13,14,15,16] += vbus   # Drain pins
q1[1,2,3,4,5,6]             += vsw   # Power Source pins
q1[7]                       += ks_h  # Kelvin Source (separate net)

# Low-side: Drain -> VSW, power Source -> GND, KS -> separate KS_L net
q2[9,10,11,12,13,14,15,16] += vsw    # Drain pins
q2[1,2,3,4,5,6]             += gnd   # Power Source pins
q2[7]                       += ks_l  # Kelvin Source (separate net)

# ----- Gate resistors (series to MOSFET gates) -----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")   # High-side gate series resistor
r2 = R_0805(value="10k")   # Low-side gate series resistor

gate_h += r1[1]
r1[2]  += q1[8]

gate_l += r2[1]
r2[2]  += q2[8]

# ----- VBUS decoupling (>=8 caps for high dv/dt loop) -----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
