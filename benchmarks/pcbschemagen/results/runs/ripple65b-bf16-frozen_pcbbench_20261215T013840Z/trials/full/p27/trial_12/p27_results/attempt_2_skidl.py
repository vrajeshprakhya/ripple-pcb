from skidl import *

# Define nets
ip_plus = Net("IP+")
ip_minus = Net("IP-")
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
isense = Net("ISENSE")

# Internal filtered input nets
filt_in_plus = Net("FILT_IN+")
filt_in_minus = Net("FILT_IN-")

# Passive component templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate INA240A1
u1 = Part("test", "INA240A1", footprint="test:INA240A1")
u1[1] += filt_in_minus   # IN- (load side)
u1[2] += gnd             # GND
u1[3] += vref            # REF2
u1[4] += gnd             # GND
u1[5] += isense          # OUT
u1[6] += vdd             # V+
u1[7] += vref            # REF1
u1[8] += filt_in_plus    # IN+ (supply side)

# Shunt resistor between IP+ and IP-
rshunt = R_0805(value="0.1")
ip_plus += rshunt[1]
rshunt[2] += ip_minus

# Input filter resistors
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
ip_plus += r1[1]
r1[2] += filt_in_plus
ip_minus += r2[1]
r2[2] += filt_in_minus

# Differential filter capacitor
c1 = C_0805(value="100nF")
filt_in_plus += c1[1]
filt_in_minus += c1[2]

# VREF filter capacitor
c2 = C_0805(value="100nF")
vref += c2[1]
c2[2] += gnd

# Power supply decoupling capacitor
c3 = C_0805(value="100nF")
vdd += c3[1]
c3[2] += gnd

ERC()
