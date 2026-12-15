from skidl import *

# Define nets
vin    = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Instantiate MOSFETs
q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# Connect high-side MOSFET
q_h[1] += vin      # Drain -> VBUS+
q_h[2] += vsw      # Source (power) -> VSW switching node
q_h[3] += NC       # Kelvin Source -> unused (no gate driver in this task)
q_h[4] += gate_h   # Gate -> GATE_H

# Connect low-side MOSFET
q_l[1] += vsw      # Drain -> VSW switching node
q_l[2] += gnd      # Source (power) -> GND
q_l[3] += NC       # Kelvin Source -> unused (no gate driver in this task)
q_l[4] += gate_l   # Gate -> GATE_L

# Decoupling capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate 8 decoupling capacitors
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

# 4 capacitors across VBUS+ and GND
c1[1] += vin
c1[2] += gnd
c2[1] += vin
c2[2] += gnd
c3[1] += vin
c3[2] += gnd
c4[1] += vin
c4[2] += gnd

# 4 capacitors across VSW and GND
c5[1] += vsw
c5[2] += gnd
c6[1] += vsw
c6[2] += gnd
c7[1] += vsw
c7[2] += gnd
c8[1] += vsw
c8[2] += gnd

ERC()
