from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives based on provided available components
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Instantiate the Crystal using the L template as a 2-pin passive component
# Since XTAL_8MHz was not in the library, we use the generic L template 
# to represent the resonator's physical presence.
xtal = L_0805(value="8MHz")

# Load Capacitors
cl1 = C_0805(value="22pF")
cl2 = C_0805(value="22pF")

# Series Damping Resistor
rs = R_0805(value="1k")

# Connections
# Crystal Pin 1 connected to XIN and Load Cap 1
xtal[1] += xin
xin += cl1[1]
cl1[2] += gnd

# Crystal Pin 2 connected to Load Cap 2 and the Series Resistor
xtal[2] += cl2[1]
cl2[2] += gnd

# Series resistor connects Crystal Pin 2 to the XOUT net
xtal[2] += rs[1]
rs[2] += xout

ERC()
