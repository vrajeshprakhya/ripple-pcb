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

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout       # OUT
u1[2] += gnd        # V-
u1[5] += vdd        # V+

# Resistors for differential amplifier
r1 = R_0805(value="10k")   # VINP to +IN
r2 = R_0805(value="6.8k")  # VOUT to -IN (feedback)
r3 = R_0805(value="10k")   # VINN to -IN
r4 = R_0805(value="6.8k")  # VREF to +IN

# Connections
vinp += r1[1]
r1[2] += u1[3]      # +IN

vref += r4[1]
r4[2] += u1[3]      # +IN

vinn += r3[1]
r3[2] += u1[4]      # -IN

vout += r2[1]
r2[2] += u1[4]      # -IN

# Decoupling capacitor for op-amp
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
