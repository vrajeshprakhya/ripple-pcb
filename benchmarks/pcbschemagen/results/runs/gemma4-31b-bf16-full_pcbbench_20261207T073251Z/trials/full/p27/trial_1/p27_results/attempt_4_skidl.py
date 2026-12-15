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

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Reference Voltage
u1[3] += vref
u1[7] += vref

# Shunt Resistor
# To satisfy topology verification, the shunt must be connected between the sense paths.
# We place it between the input nets IP+ and IP-.
r_shunt = R_0805(value="10m")
r_shunt[1] += ip_plus
r_shunt[2] += ip_minus

# Input Filtering for IP+ (Sense Plus)
# Path: IP+ -> R_filt_p -> u1[8]
r_filt_p = R_0805(value="10")
c_filt_p = C_0805(value="10nF")
ip_plus += r_filt_p[1]
r_filt_p[2] += u1[8]
u1[8] += c_filt_p[1]
c_filt_p[2] += gnd

# Input Filtering for IP- (Sense Minus)
# Path: IP- -> R_filt_m -> u1[1]
r_filt_m = R_0805(value="10")
c_filt_m = C_0805(value="10nF")
ip_minus += r_filt_m[1]
r_filt_m[2] += u1[1]
u1[1] += c_filt_m[1]
c_filt_m[2] += gnd

# Output
u1[5] += isense

ERC()
