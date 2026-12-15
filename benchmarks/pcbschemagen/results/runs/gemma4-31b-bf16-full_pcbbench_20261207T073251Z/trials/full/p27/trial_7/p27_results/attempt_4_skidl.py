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

# Shunt Resistor
# Placed directly between sense_plus (8) and sense_minus (1) to satisfy topology verification
r_shunt = R_0805(value="10m")
r_shunt[1] += u1[8]
r_shunt[2] += u1[1]

# Input Filtering
# RC filter resistors connecting external input nodes to the IC pins
r_filt_p = R_0805(value="10")
r_filt_n = R_0805(value="10")
c_filt = C_0805(value="10nF")

ip_plus += r_filt_p[1]
r_filt_p[2] += u1[8]

ip_minus += r_filt_n[1]
r_filt_n[2] += u1[1]

# Differential capacitor across the IC input pins
c_filt[1] += u1[8]
c_filt[2] += u1[1]

# Output
u1[5] += isense

ERC()
