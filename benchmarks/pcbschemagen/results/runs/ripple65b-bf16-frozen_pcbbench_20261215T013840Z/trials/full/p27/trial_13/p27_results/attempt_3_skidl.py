from skidl import *

# Nets
vdd      = Net("VDD")
gnd      = Net("GND")
vref     = Net("VREF")
ip_plus  = Net("IP+")
ip_minus = Net("IP-")
isense   = Net("ISENSE")

# Filtered input nets
in_plus_f  = Net("IN_PLUS_FILT")
in_minus_f = Net("IN_MINUS_FILT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# INA240A1 current sense amplifier
u1 = Part("test", "INA240A1", footprint="test:INA240A1")
u1[1] += in_minus_f      # IN-
u1[2] += gnd             # GND
u1[3] += vref            # REF2
u1[4] += gnd             # GND
u1[5] += isense          # OUT
u1[6] += vdd             # V+
u1[7] += vref            # REF1
u1[8] += in_plus_f       # IN+

# Shunt resistor between IP+ and IP- (100mOhm)
r_shunt = R_0805(value="100m")
r_shunt[1] += ip_plus
r_shunt[2] += ip_minus

# Input filter resistors (1k)
r1 = R_0805(value="1k")
r1[1] += ip_plus
r1[2] += in_plus_f

r2 = R_0805(value="1k")
r2[1] += ip_minus
r2[2] += in_minus_f

# Input filter capacitors (100nF to GND)
c1 = C_0805(value="100nF")
c1[1] += in_plus_f
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += in_minus_f
c2[2] += gnd

# Decoupling capacitor for INA240 (100nF)
c3 = C_0805(value="100nF")
c3[1] += vdd
c3[2] += gnd

ERC()
