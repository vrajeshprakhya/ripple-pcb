from skidl import *

# Define Nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Components
# Crystal: 8MHz
xtal = Part("test", "Crystal", value="8MHz", footprint="test:Crystal")

# Load Capacitors: 22pF
cl1 = C_0805(value="22pF")
cl2 = C_0805(value="22pF")

# Series damping resistor: 1k
rs = R_0805(value="1k")

# Connections
# XIN path: MCU XIN -> Crystal Pin 1 -> Load Cap 1 -> GND
xin += xtal[1]
xin += cl1[1]
cl1[2] += gnd

# XOUT path: MCU XOUT -> Series Resistor -> Crystal Pin 2 -> Load Cap 2 -> GND
xout += rs[1]
rs[2] += xtal[2]
xtal[2] += cl2[1]
cl2[2] += gnd

ERC()
