from skidl import *

# Nets
ip_plus = Net("IP+")
ip_minus = Net("IP-")
vdd = Net("VDD")
gnd = Net("GND")
vref = Net("VREF")
isense = Net("ISENSE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# INA240A1 current sense amplifier
u1 = Part("test", "INA240A1", footprint="test:INA240A1")

# Input filtering resistors (10 ohm series)
r1 = R_0805(value="10")
r2 = R_0805(value="10")

# Input filtering capacitors (100 nF to GND)
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Decoupling capacitor (100 nF between VDD and GND)
c3 = C_0805(value="100nF")

# Connect INA240A1 pins
u1[1] += r2[2]      # IN- (pin 1) -> series resistor r2
u1[2] += gnd        # GND
u1[3] += gnd        # REF2 -> GND
u1[4] += gnd        # GND
u1[5] += isense     # OUT (pin 5) -> ISENSE
u1[6] += vdd        # V+ (pin 6) -> VDD
u1[7] += vref       # REF1 (pin 7) -> VREF
u1[8] += r1[2]      # IN+ (pin 8) -> series resistor r1

# Connect input filter resistors to external nodes
r1[1] += ip_plus
r2[1] += ip_minus

# Connect input filter capacitors to GND
c1[1] += u1[8]
c1[2] += gnd
c2[1] += u1[1]
c2[2] += gnd

# Decoupling capacitor
c3[1] += vdd
c3[2] += gnd

ERC()
