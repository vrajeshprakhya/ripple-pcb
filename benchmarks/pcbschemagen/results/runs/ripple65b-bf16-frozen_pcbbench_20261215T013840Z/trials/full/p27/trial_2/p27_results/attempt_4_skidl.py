from skidl import *

# Nets (signals, power rails)
ip_plus  = Net("IP+")
ip_minus = Net("IP-")
vdd      = Net("VDD")
gnd      = Net("GND")
vref     = Net("VREF")
isense   = Net("ISENSE")

# IC: bidirectional current sense amplifier
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Power supply (pin 6 = V+, pin 2 & 4 = GND)
u1[6] += vdd
u1[2] += gnd
u1[4] += gnd

# Reference pins (pin 7 = REF1, pin 3 = REF2) for mid-rail output bias
u1[7] += vref
u1[3] += vref

# Output (pin 5)
u1[5] += isense

# Analog inputs (pin 8 = IN+, pin 1 = IN-)
u1[8] += ip_plus
u1[1] += ip_minus

# --- Decoupling ---
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c_decoupling = C_0805(value="100nF")
c_decoupling[1] += vdd
c_decoupling[2] += gnd

# --- Shunt resistor between IP+ and IP- ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_shunt = R_0805(value="1m")
r_shunt[1] += ip_plus
r_shunt[2] += ip_minus

# --- Input RC filtering ---
r1 = R_0805(value="1k")
r2 = R_0805(value="1k")

c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# IP+ -> R1 -> IN+ (pin 8), with shunt cap c1 to GND
ip_plus += r1[1]
r1[2] += u1[8]
c1[1] += u1[8]
c1[2] += gnd

# IP- -> R2 -> IN- (pin 1), with shunt cap c2 to GND
ip_minus += r2[1]
r2[2] += u1[1]
c2[1] += u1[1]
c2[2] += gnd

ERC()
