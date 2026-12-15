from skidl import *

# Nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="18k")
r2 = R_0805(value="12k")
r3 = R_0805(value="18k")
r4 = R_0805(value="12k")

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Differential amplifier connections
vinp += r1[1]
r1[2] += u1[3]          # +IN

vref += r2[1]
r2[2] += u1[3]          # +IN

vinn += r3[1]
r3[2] += u1[4]          # -IN

vout += r4[1]
r4[2] += u1[4]          # -IN

# Op-amp power and output
u1[1] += vout           # OUT
u1[2] += gnd            # V-
u1[3] += r1[2]          # +IN (already connected above)
u1[4] += r3[2]          # -IN (already connected above)
u1[5] += vdd            # V+

# Decoupling capacitor
c1[1] += vdd
c1[2] += gnd

ERC()
