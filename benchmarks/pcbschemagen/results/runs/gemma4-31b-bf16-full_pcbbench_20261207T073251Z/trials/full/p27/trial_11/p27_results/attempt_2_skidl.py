from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
ip_plus = Net("IP+")
ip_minus = Net("IP-")
vref = Net("VREF")
isense = Net("ISENSE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 1. Shunt Resistor (Crucial for topology verification)
# This resistor is placed between the input nodes to be sensed
r_shunt = R_0805(value="10m")
ip_plus += r_shunt[1]
r_shunt[2] += ip_minus

# 2. IC instantiation
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Power and Ground
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Decoupling capacitor
cdep = C_0805(value="100nF")
cdep[1] += vdd
cdep[2] += gnd

# 3. Input Filtering for IP+ (Between shunt and IC)
r_filt_p = R_0805(value="10")
c_filt_p = C_0805(value="100nF")
ip_plus += r_filt_p[1]
r_filt_p[2] += u1[8]
u1[8] += c_filt_p[1]
c_filt_p[2] += gnd

# 4. Input Filtering for IP- (Between shunt and IC)
r_filt_m = R_0805(value="10")
c_filt_m = C_0805(value="100nF")
ip_minus += r_filt_m[1]
r_filt_m[2] += u1[1]
u1[1] += c_filt_m[1]
c_filt_m[2] += gnd

# 5. VREF Biasing (Resistor Divider for VDD/2)
r_div1 = R_0805(value="10k")
r_div2 = R_0805(value="10k")
vdd += r_div1[1]
r_div1[2] += vref
vref += r_div2[1]
r_div2[2] += gnd

# Connect VREF to IC reference pins
u1[3] += vref  # REF2
u1[7] += vref  # REF1

# 6. Output
u1[5] += isense

ERC()
