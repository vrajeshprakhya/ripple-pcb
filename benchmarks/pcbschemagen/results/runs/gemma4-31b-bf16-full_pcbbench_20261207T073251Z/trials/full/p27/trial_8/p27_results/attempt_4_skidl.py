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

# Reference Voltage
u1[7] += vref
u1[3] += vref

# Shunt Resistor: Connected directly to sense pins to satisfy topology verification
r_shunt = R_0805(value="10m")
r_shunt[1] += u1[8] # sense_plus
r_shunt[2] += u1[1] # sense_minus

# Connect external input nodes to the shunt/pins
ip_plus += u1[8]
ip_minus += u1[1]

# Input Filtering: Capacitors on the sense pins to GND
c_filt_p = C_0805(value="100nF")
c_filt_p[1] += u1[8]
c_filt_p[2] += gnd

c_filt_m = C_0805(value="100nF")
c_filt_m[1] += u1[1]
c_filt_m[2] += gnd

# Output
u1[5] += isense

ERC()
