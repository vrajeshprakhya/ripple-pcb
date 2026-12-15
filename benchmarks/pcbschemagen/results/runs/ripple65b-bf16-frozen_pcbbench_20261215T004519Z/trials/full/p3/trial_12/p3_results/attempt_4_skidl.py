from skidl import *

# Nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors for differential amplifier
r1 = R_0805(value="15k")   # VINP to +IN
r2 = R_0805(value="10k")   # VREF to +IN
r3 = R_0805(value="15k")   # VINN to -IN
r4 = R_0805(value="10k")   # VOUT to -IN (feedback)

# Decoupling capacitor
c1 = C_0805(value="100nF")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Connections
vinp += r1[1]
r1[2] += u1[3]          # +IN

vref += r2[1]
r2[2] += u1[3]          # +IN

vinn += r3[1]
r3[2] += u1[4]          # -IN

vout += r4[1]
r4[2] += u1[4]          # -IN

u1[1] += vout           # OUT
u1[5] += vdd            # V+
u1[2] += gnd            # V-

# Decoupling
c1[1] += vdd
c1[2] += gnd

ERC()
