from skidl import *

# Define nets
xin  = Net("XIN")
xout = Net("XOUT")
gnd  = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Crystal - using a generic Part as it's a 2-pin passive device
# Footprint matches part name as per IC rules, but for passives we use specific ones.
# Since XTAL is essentially a 2-pin passive, we define it explicitly.
xtal = Part("test", "XTAL", value="8MHz", footprint="test:XTAL_0805")

# Series damping resistor to limit drive level
rs1 = R_0805(value="1k")

# Load capacitors
c1 = C_0805(value="22pF")
c2 = C_0805(value="22pF")

# Connections
# Path: XOUT -> Crystal -> Resistor -> XIN
xout += xtal[1]
xtal[2] += rs1[1]
rs1[2] += xin

# Load capacitors to GND
xin  += c1[1]
c1[2] += gnd

xout += c2[1]
c2[2] += gnd

ERC()
