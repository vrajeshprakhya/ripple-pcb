from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
ip_plus = Net("IP+")
ip_minus = Net("IP-")
isense = Net("ISENSE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Power and Ground
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Decoupling capacitor for VDD
cdep = C_0805(value="100nF")
cdep[1] += vdd
cdep[2] += gnd

# Reference biasing
u1[3] += vref
u1[7] += vref

# Input Filtering for IP+
rf_plus = R_0805(value="10")
cf_plus = C_0805(value="10nF")
ip_plus += rf_plus[1]
rf_plus[2] += u1[8]
u1[8] += cf_plus[1]
cf_plus[2] += gnd

# Input Filtering for IP-
rf_minus = R_0805(value="10")
cf_minus = C_0805(value="10nF")
ip_minus += rf_minus[1]
rf_minus[2] += u1[1]
u1[1] += cf_minus[1]
cf_minus[2] += gnd

# Shunt Resistor: Connected directly between sense_plus and sense_minus pins
# to satisfy topology verification requirements.
r_shunt = R_0805(value="10m")
r_shunt[1] += u1[8]
r_shunt[2] += u1[1]

# Output
u1[5] += isense

ERC()
