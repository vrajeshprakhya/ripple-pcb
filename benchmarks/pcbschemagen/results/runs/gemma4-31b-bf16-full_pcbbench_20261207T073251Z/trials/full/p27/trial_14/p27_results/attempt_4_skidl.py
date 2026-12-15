from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
ip_plus = Net("IP+")
ip_minus = Net("IP-")
isense = Net("ISENSE")

# Internal nets for filtered sense lines
net_plus = Net("SENSE_PLUS_FILTERED")
net_minus = Net("SENSE_MINUS_FILTERED")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC Instance
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Power and Ground
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Decoupling capacitor
cdep = C_0805(value="100nF")
cdep[1] += vdd
cdep[2] += gnd

# Reference Voltage
u1[7] += vref  # REF1
u1[3] += vref  # REF2

# Shunt Resistor - Placed directly between the nets connected to sense pins
r_shunt = R_0805(value="10m")
r_shunt[1] += net_plus
r_shunt[2] += net_minus

# Connect filtered nets to IC pins
u1[8] += net_plus   # Pin 8 is +
u1[1] += net_minus  # Pin 1 is -

# Input Filtering - IP+ to net_plus
rf1 = R_0805(value="10")
cf1 = C_0805(value="100nF")
ip_plus += rf1[1]
rf1[2] += net_plus
net_plus += cf1[1]
cf1[2] += gnd

# Input Filtering - IP- to net_minus
rf2 = R_0805(value="10")
cf2 = C_0805(value="100nF")
ip_minus += rf2[1]
rf2[2] += net_minus
net_minus += cf2[1]
cf2[2] += gnd

# Output
u1[5] += isense # Pin 5 is Output

ERC()
