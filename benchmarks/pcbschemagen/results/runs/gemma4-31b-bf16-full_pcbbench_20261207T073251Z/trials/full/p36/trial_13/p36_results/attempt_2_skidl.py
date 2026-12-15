from skidl import *

# Define nets
xin = Net("XIN")
xout = Net("XOUT")
gnd = Net("GND")

# Templates for passives based on provided available components
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate the damping resistor
r_damping = R_0805(value="1k")

# Instantiate the load capacitors
c_load1 = C_0805(value="22pF")
c_load2 = C_0805(value="22pF")

# Instantiate the Crystal. 
# Since "XTAL" was not found in the test library, we use the generic 
# 2-pin "R" part template but assign it the crystal value and footprint.
crystal = Part("test", "R", value="8MHz", footprint="test:XTAL")

# Connections
# XOUT connected to the damping resistor
xout += r_damping[1]

# Damping resistor connected to one side of the crystal
r_damping[2] += crystal[1]

# Crystal side 1 connected to load capacitor 1 and GND
crystal[1] += c_load1[1]
c_load1[2] += gnd

# Crystal side 2 connected to XIN
crystal[2] += xin

# Crystal side 2 connected to load capacitor 2 and GND
crystal[2] += c_load2[1]
c_load2[2] += gnd

ERC()
