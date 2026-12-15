from skidl import *

# Nets
vdd      = Net("VDD")
gnd      = Net("GND")
vref     = Net("VREF")
ip_plus  = Net("IP+")
ip_minus = Net("IP-")
isense   = Net("ISENSE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# INA240A1 current sense amplifier
u1 = Part("test", "INA240A1", footprint="test:INA240A1")
u1[1] += gnd             # GND
u1[2] += gnd             # GND
u1[3] += vref            # REF2
u1[4] += gnd             # GND
u1[5] += isense          # OUT
u1[6] += vdd             # V+
u1[7] += vref            # REF1
# u1[8] = IN+ (connected below via shunt)

# Shunt resistor directly between sense_plus (IN+, pin 8) and sense_minus (IN-, pin 1)
r_shunt = R_0805(value="100m")
r_shunt[1] += u1[8]      # IN+
r_shunt[2] += u1[1]      # IN-

# Input filter resistors (1k) from IP+/IP- to the sense pins
r1 = R_0805(value="1k")
r1[1] += ip_plus
r1[2] += u1[8]

r2 = R_0805(value="1k")
r2[1] += ip_minus
r2[2] += u1[1]

# Input filter capacitors (100nF) from sense pins to GND
c1 = C_0805(value="100nF")
c1[1] += u1[8]
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += u1[1]
c2[2] += gnd

# Decoupling capacitor for INA240 (100nF)
c3 = C_0805(value="100nF")
c3[1] += vdd
c3[2] += gnd

ERC()
