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

# Instantiate IC
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Power and Ground
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Reference Biasing
u1[3] += vref
u1[7] += vref

# Shunt Resistor
# Connected directly between sense_plus (8) and sense_minus (1)
r_shunt = R_0805(value="10m")
r_shunt[1] += u1[8]
r_shunt[2] += u1[1]

# Input Filtering
# RC filter placed before the shunt to avoid breaking the shunt-to-IC connection
r_filt1 = R_0805(value="10")
r_filt2 = R_0805(value="10")
c_filt = C_0805(value="10nF")

ip_plus += r_filt1[1]
r_filt1[2] += u1[8]

ip_minus += r_filt2[1]
r_filt2[2] += u1[1]

# Differential filter capacitor across the IC input pins
u1[8] += c_filt[1]
u1[1] += c_filt[2]

# Output
u1[5] += isense

ERC()
