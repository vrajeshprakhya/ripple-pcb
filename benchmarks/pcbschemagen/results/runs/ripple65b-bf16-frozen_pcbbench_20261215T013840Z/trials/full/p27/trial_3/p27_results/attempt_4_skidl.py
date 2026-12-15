from skidl import *

# Nets
ip_pos = Net("IP+")
ip_neg = Net("IP-")
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
isense = Net("ISENSE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Resistors
r_shunt = R_0805(value="0.1")   # shunt directly across sense pins
r1 = R_0805(value="100")        # IP+ series filter
r2 = R_0805(value="100")        # IP- series filter
r3 = R_0805(value="10k")        # VREF top
r4 = R_0805(value="10k")        # VREF bottom

# Capacitors
c1 = C_0805(value="100nF")      # differential input filter
c2 = C_0805(value="100nF")      # VREF bypass
c3 = C_0805(value="100nF")      # VDD decoupling

# Shunt resistor directly between sense_plus (pin 8) and sense_minus (pin 1)
u1[8] += r_shunt[1]
r_shunt[2] += u1[1]

# Input filtering: external IP+/IP- through series resistors to sense pins
ip_pos += r1[1]
r1[2] += u1[8]  # IN+ / sense_plus
ip_neg += r2[1]
r2[2] += u1[1]  # IN- / sense_minus

# Differential cap across amplifier inputs
c1[1] += u1[8]
c1[2] += u1[1]

# Power connections
u1[6] += vdd   # V+
u1[2] += gnd   # GND
u1[4] += gnd   # GND

# VREF bias connections
u1[3] += vref  # REF2
u1[7] += vref  # REF1

# Output
u1[5] += isense

# VREF divider
vdd += r3[1]
r3[2] += vref
vref += r4[1]
r4[2] += gnd

# VREF bypass
c2[1] += vref
c2[2] += gnd

# VDD decoupling
c3[1] += vdd
c3[2] += gnd

ERC()
