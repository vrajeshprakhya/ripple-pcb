from skidl import *

# Nets
ip_plus = Net("IP+")
ip_minus = Net("IP-")
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
isense = Net("ISENSE")

# Filtered input nets
ip_plus_f = Net("IP+_F")
ip_minus_f = Net("IP-_F")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Input filtering
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="100nF")

ip_plus += r1[1]
r1[2] += ip_plus_f
ip_minus += r2[1]
r2[2] += ip_minus_f
c1[1] += ip_plus_f
c1[2] += ip_minus_f

# IC connections
u1[1] += ip_minus_f  # IN-
u1[2] += gnd         # GND
u1[3] += vref        # REF2
u1[4] += gnd         # GND
u1[5] += isense      # OUT
u1[6] += vdd         # V+
u1[7] += vref        # REF1
u1[8] += ip_plus_f   # IN+

# Decoupling
c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

ERC()
