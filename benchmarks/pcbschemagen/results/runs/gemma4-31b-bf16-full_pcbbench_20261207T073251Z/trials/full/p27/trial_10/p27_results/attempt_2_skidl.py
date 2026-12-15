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

# Shunt Resistor: Essential for current sensing topology
# Placed between IP+ and IP-
r_shunt = R_0805(value="10m")
r_shunt[1] += ip_plus
r_shunt[2] += ip_minus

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

# Reference Voltage biasing
u1[3] += vref  # REF2
u1[7] += vref  # REF1

# Input Filtering for IP+ (from shunt to IC)
r_filt_p = R_0805(value="10")
c_filt_p = C_0805(value="100nF")
ip_plus += r_filt_p[1]
r_filt_p[2] += u1[8]  # Connect to IN+
c_filt_p[1] += u1[8]
c_filt_p[2] += gnd

# Input Filtering for IP- (from shunt to IC)
r_filt_m = R_0805(value="10")
c_filt_m = C_0805(value="100nF")
ip_minus += r_filt_m[1]
r_filt_m[2] += u1[1]  # Connect to IN-
c_filt_m[1] += u1[1]
c_filt_m[2] += gnd

# Output
u1[5] += isense

ERC()
