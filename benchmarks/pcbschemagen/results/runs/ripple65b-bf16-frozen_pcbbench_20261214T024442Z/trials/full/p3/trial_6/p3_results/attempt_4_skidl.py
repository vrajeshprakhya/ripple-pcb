from skidl import *

# Power and ground nets
vdd = Net("VDD")
gnd = Net("GND")

# Input and output nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")

# Op-amp instantiation
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout          # OUT
u1[2] += gnd           # V-
u1[3] += ...           # +IN (connected below)
u1[4] += ...           # -IN (connected below)
u1[5] += vdd           # V+

# Resistor template and instances
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="15k")   # VINP to +IN
r2 = R_0805(value="10k")   # VOUT to -IN
r3 = R_0805(value="15k")   # VINN to -IN
r4 = R_0805(value="10k")   # VREF to +IN

# Capacitor template and instance for decoupling
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")

# Connections
vinp += r1[1]
r1[2] += u1[3]

vinn += r3[1]
r3[2] += u1[4]

vref += r4[1]
r4[2] += u1[3]

vout += u1[1]
vout += r2[1]
r2[2] += u1[4]

# Decoupling capacitor
c1[1] += vdd
c1[2] += gnd

ERC()
