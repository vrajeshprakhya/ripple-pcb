from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus   = Net("VBUS+")     # 48 V input bus
vsw    = Net("VSW")       # Half-bridge switching node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# High-side MOSFET  (BSC052N08NS5, 80 V / 5.2 mohm, TDSON-8)
#   Pins 1,2,3 = Source ; Pin 4 = Gate ; Pins 5,6,7,8,9 = Drain
# ------------------------------------------------------------------
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3]           += vsw        # Source -> VSW
q1[4]                 += gate_h     # Gate   -> GATE_H
q1[5, 6, 7, 8, 9]     += vbus       # Drain  -> VBUS+

# ------------------------------------------------------------------
# Low-side MOSFET  (BSC052N08NS5)
#   Source -> GND ; Gate -> GATE_L ; Drain -> VSW
# ------------------------------------------------------------------
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[1, 2, 3]           += gnd        # Source -> GND
q2[4]                 += gate_l     # Gate   -> GATE_L
q2[5, 6, 7, 8, 9]     += vsw        # Drain  -> VSW

# ------------------------------------------------------------------
# Gate series resistors (1 kOhm) - EMI damping / gate protection
# ------------------------------------------------------------------
rg1 = R_0805(value="1k")
gate_h += rg1[1]
rg1[2] += q1[4]

rg2 = R_0805(value="1k")
gate_l += rg2[1]
rg2[2] += q2[4]

# ------------------------------------------------------------------
# Gate pull-down resistors (10 kOhm) - default OFF if input floats
# ------------------------------------------------------------------
rpd1 = R_0805(value="10k")
q1[4] += rpd1[1]
rpd1[2] += vsw        # pull-down to high-side source

rpd2 = R_0805(value="10k")
q2[4] += rpd2[1]
rpd2[2] += gnd        # pull-down to low-side source

# ------------------------------------------------------------------
# VBUS high-dv/dt decoupling: 8 x 100 nF from VBUS+ to GND
# ------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
