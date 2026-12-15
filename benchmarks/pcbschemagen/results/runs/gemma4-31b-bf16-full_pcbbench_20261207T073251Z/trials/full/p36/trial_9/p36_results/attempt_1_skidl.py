from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")
vdd = Net("VDD")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal Oscillator Components
# Using a generic Crystal part from the test library
xtal = Part("test", "Crystal", value="8MHz", footprint="test:Crystal")

# Load Capacitors (Typical 22pF for 8MHz crystals)
cl1 = C_0805(value="22pF")
cl2 = C_0805(value="22pF")

# Series Damping Resistor
rs1 = R_0805(value="1k")

# Decoupling capacitor for the 3.3V supply
cdec = C_0805(value="100nF")

# Connections
# Crystal and Damping Resistor path
# XOUT -> Rs1 -> Crystal -> XIN
xout += rs1[1]
rs1[2] += xtal[1]
xtal[2] += xin

# Load Capacitors to GND
xin += cl1[1]
cl1[2] += gnd

xout += cl2[1]
cl2[2] += gnd

# Power Decoupling
vdd += cdec[1]
cdec[2] += gnd

ERC()
