from skidl import *

# Define nets
ip_plus = Net("IP+")
ip_minus = Net("IP-")
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
isense = Net("ISENSE")

# Internal nets for filtered sense nodes
ip_plus_f = Net("IP+_F")
ip_minus_f = Net("IP-_F")

# Instantiate INA240A1
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Connect INA240A1
u1[1] += ip_minus_f   # IN- to filtered IP-
u1[2] += gnd          # GND
u1[3] += vref         # REF2 to VREF
u1[4] += gnd          # GND
u1[5] += isense       # OUT to ISENSE
u1[6] += vdd          # V+ to VDD
u1[7] += vref         # REF1 to VREF
u1[8] += ip_plus_f    # IN+ to filtered IP+

# Shunt resistor between sense_plus and sense_minus (the measured element)
rshunt = Part("test", "R", value="1", footprint="test:R_0805")
rshunt[1] += ip_plus_f
rshunt[2] += ip_minus_f

# Input filtering resistors
r1 = Part("test", "R", value="100", footprint="test:R_0805")
r2 = Part("test", "R", value="100", footprint="test:R_0805")
ip_plus += r1[1]
r1[2] += ip_plus_f
ip_minus += r2[1]
r2[2] += ip_minus_f

# Differential filter capacitor
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += ip_plus_f
c1[2] += ip_minus_f

# VREF divider (10k/10k from 3.3V -> 1.65V)
r3 = Part("test", "R", value="10k", footprint="test:R_0805")
r4 = Part("test", "R", value="10k", footprint="test:R_0805")
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
vdd += r3[1]
r3[2] += vref
vref += r4[1]
r4[2] += gnd
c2[1] += vref
c2[2] += gnd

# Decoupling capacitor for INA240A1
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += vdd
c3[2] += gnd

ERC()
