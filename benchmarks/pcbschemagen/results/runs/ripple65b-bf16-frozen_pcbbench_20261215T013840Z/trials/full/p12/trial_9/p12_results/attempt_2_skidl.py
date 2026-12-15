from skidl import *

# ---------------- Power / control nets ----------------
vbus  = Net("VBUS+")
vsw   = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd   = Net("GND")

# ---------------- Power stage MOSFETs ----------------
# Q1 = High-side switch (BSC052N08NS5, TDSON-8)
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5, 6, 7, 8, 9] += vbus   # Drain pads -> VBUS+
q1[1, 2, 3]       += vsw    # Source pads -> VSW (switching node)
q1[4]             += gate_h # Gate -> GATE_H

# Q2 = Low-side switch (BSC052N08NS5, TDSON-8)
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5, 6, 7, 8, 9] += vsw    # Drain pads -> VSW (switching node)
q2[1, 2, 3]       += gnd    # Source pads -> GND
q2[4]             += gate_l # Gate -> GATE_L

# ---------------- Decoupling capacitors ----------------
# At least 8 x 100nF required for the high dv/dt loop.
# Split: 4 across VBUS+/GND (input rail), 4 across VSW/GND (output rail).
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input rail decoupling: VBUS+ to GND
c1 = C_0805(value="100nF"); c1[1] += vbus; c1[2] += gnd
c2 = C_0805(value="100nF"); c2[1] += vbus; c2[2] += gnd
c3 = C_0805(value="100nF"); c3[1] += vbus; c3[2] += gnd
c4 = C_0805(value="100nF"); c4[1] += vbus; c4[2] += gnd

# Output node decoupling: VSW to GND
c5 = C_0805(value="100nF"); c5[1] += vsw; c5[2] += gnd
c6 = C_0805(value="100nF"); c6[1] += vsw; c6[2] += gnd
c7 = C_0805(value="100nF"); c7[1] += vsw; c7[2] += gnd
c8 = C_0805(value="100nF"); c8[1] += vsw; c8[2] += gnd

ERC()
