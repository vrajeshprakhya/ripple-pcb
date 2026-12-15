from skidl import *

# Define nets
vbus_p = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")
kelvin_src_h = Net("KELVIN_SRC_H")   # High-side Kelvin source return (for gate driver GND2)
kelvin_src_l = Net("KELVIN_SRC_L")   # Low-side Kelvin source return (for gate driver GND)

# High-side MOSFET (IMLT65R015M2H, TOLL 650V SiC)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus_p          # Drain pins 9-16 -> VBUS+
q1[1,2,3,4,5,6] += vsw                         # Source pins 1-6 -> VSW
q1[7] += kelvin_src_h                          # Kelvin source pin 7 -> dedicated Kelvin net (NOT VSW)
q1[8] += gate_h                                # Gate pin 8 -> GATE_H

# Low-side MOSFET (IMLT65R015M2H, TOLL 650V SiC)
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw              # Drain pins 9-16 -> VSW
q2[1,2,3,4,5,6] += gnd                         # Source pins 1-6 -> GND
q2[7] += kelvin_src_l                          # Kelvin source pin 7 -> dedicated Kelvin net (NOT GND)
q2[8] += gate_l                                # Gate pin 8 -> GATE_L

# High dv/dt decoupling on VBUS+ (>=8 required)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
