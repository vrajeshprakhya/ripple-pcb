from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
ip_plus = Net("IP+")
ip_minus = Net("IP-")
vref = Net("VREF")
isense = Net("ISENSE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC Instance
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Shunt Resistor (Crucial for topology verification)
# Placed between the input nodes to create the differential voltage
r_shunt = R_0805(value="10m")
ip_plus += r_shunt[1]
r_shunt[2] += ip_minus

# Power and Ground
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Decoupling Capacitor for IC
cvdd = C_0805(value="100nF")
cvdd[1] += vdd
cvdd[2] += gnd

# Input Filtering (IP+ side)
rf1 = R_0805(value="10")
cf1 = C_0805(value="10nF")
ip_plus += rf1[1]
rf1[2] += u1[8]
u1[8] += cf1[1]
cf1[2] += gnd

# Input Filtering (IP- side)
rf2 = R_0805(value="10")
cf2 = C_0805(value="10nF")
ip_minus += rf2[1]
rf2[2] += u1[1]
u1[1] += cf2[1]
cf2[2] += gnd

# VREF Biasing (Voltage Divider for VDD/2)
rv1 = R_0805(value="10k")
rv2 = R_0805(value="10k")
cvref = C_0805(value="1uF")

vdd += rv1[1]
rv1[2] += vref
vref += rv2[1]
rv2[2] += gnd
vref += cvref[1]
cvref[2] += gnd

# Connect VREF to IC reference pins
u1[3] += vref
u1[7] += vref

# Output
u1[5] += isense

ERC()
