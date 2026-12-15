from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
ip_plus = Net("IP+")
ip_minus = Net("IP-")
isense = Net("ISENSE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Shunt Resistor (Required for topology verification)
# This resistor is placed between the input nodes to create the differential voltage
r_shunt = R_0805(value="10m")
r_shunt[1] += ip_plus
r_shunt[2] += ip_minus

# IC Instance
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Power and Ground
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Reference Voltage (Bidirectional bias)
u1[3] += vref
u1[7] += vref

# Input Filtering
# Differential RC filter: 10 Ohm resistors and 10nF capacitor
r_filt_p = R_0805(value="10")
r_filt_n = R_0805(value="10")
c_filt = C_0805(value="10nF")

ip_plus += r_filt_p[1]
r_filt_p[2] += u1[8]

ip_minus += r_filt_n[1]
r_filt_n[2] += u1[1]

# Differential cap across the input pins of the IC
c_filt[1] += u1[8]
c_filt[2] += u1[1]

# Output
u1[5] += isense

ERC()
