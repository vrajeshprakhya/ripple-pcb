from skidl import *

# Nets
ip_plus = Net("IP+")
ip_minus = Net("IP-")
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
isense = Net("ISENSE")

# Internal filtered nodes
ip_f = Net("IP_F+")
im_f = Net("IP_F-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Shunt resistor (directly between INA sense inputs)
r_shunt = R_0805(value="0.1")

# Input filtering resistors
r1 = R_0805(value="1k")
r2 = R_0805(value="1k")

# Input filtering capacitors
c1 = C_0805(value="100nF")  # IP+ to GND
c2 = C_0805(value="100nF")  # IP- to GND
c3 = C_0805(value="100nF")  # Differential

# Decoupling for INA240A1
c4 = C_0805(value="100nF")  # VDD to GND

# VREF decoupling
c5 = C_0805(value="100nF")  # VREF to GND

# INA240A1
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Connect INA240A1
u1[1] += im_f   # IN-
u1[2] += gnd    # GND
u1[3] += vref   # REF2
u1[4] += gnd    # GND
u1[5] += isense # OUT
u1[6] += vdd    # V+
u1[7] += vref   # REF1
u1[8] += ip_f   # IN+

# Shunt resistor between INA sense inputs
ip_f += r_shunt[1]
r_shunt[2] += im_f

# Input filter connections
ip_plus += r1[1]
r1[2] += ip_f
ip_minus += r2[1]
r2[2] += im_f

# Capacitors to ground
ip_f += c1[1]
c1[2] += gnd
im_f += c2[1]
c2[2] += gnd

# Differential capacitor
ip_f += c3[1]
c3[2] += im_f

# Decoupling
vdd += c4[1]
c4[2] += gnd

# VREF decoupling
vref += c5[1]
c5[2] += gnd

ERC()
