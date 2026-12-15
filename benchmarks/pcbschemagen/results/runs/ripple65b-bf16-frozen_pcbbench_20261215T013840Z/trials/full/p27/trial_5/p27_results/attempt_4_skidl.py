from skidl import *

# Nets
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
ip_pos = Net("IP+")
ip_neg = Net("IP-")
isense = Net("ISENSE")

# IC
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Shunt resistor between IP+ and IP-
r_shunt = R_0805(value="0.1")
ip_pos += r_shunt[1]
r_shunt[2] += ip_neg

# VREF divider: VDD -> R1 -> VREF -> R2 -> GND
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vdd += r1[1]
r1[2] += vref
vref += r2[1]
r2[2] += gnd

# VREF bypass capacitor
c_vref = C_0805(value="100nF")
c_vref[1] += vref
c_vref[2] += gnd

# Input series resistors
r3 = R_0805(value="1k")
r4 = R_0805(value="1k")
ip_pos += r3[1]
r3[2] += u1[8]  # IN+
ip_neg += r4[1]
r4[2] += u1[1]  # IN-

# Differential input filter capacitor
c_diff = C_0805(value="100nF")
c_diff[1] += u1[8]
c_diff[2] += u1[1]

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# IC connections
u1[2] += gnd      # GND
u1[4] += gnd      # GND
u1[6] += vdd      # V+
u1[7] += vref     # REF1
u1[3] += vref     # REF2
u1[5] += isense   # OUT

ERC()
