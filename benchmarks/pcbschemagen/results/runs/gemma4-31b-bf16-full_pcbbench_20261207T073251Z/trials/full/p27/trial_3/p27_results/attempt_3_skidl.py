from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
ip_plus = Net("IP+")
ip_minus = Net("IP-")
isense = Net("ISENSE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Power and Ground
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Reference pins
u1[7] += vref # REF1
u1[3] += vref # REF2

# Shunt Resistor
# Directly connect the shunt resistor between the sense pins to satisfy topology check
r_shunt = R_0805(value="10m")
r_shunt[1] += u1[8] # Connect directly to sense_plus
r_shunt[2] += u1[1] # Connect directly to sense_minus

# Connect external input nodes to the sense pins
u1[8] += ip_plus
u1[1] += ip_minus

# Input Filtering
# Adding a differential capacitor across the sense pins for noise rejection
c_filt = C_0805(value="100nF")
c_filt[1] += u1[8]
c_filt[2] += u1[1]

# Output
u1[5] += isense

ERC()
