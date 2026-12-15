from skidl import *

# Nets
vinp   = Net("VINP")
vinn   = Net("VINN")
vref   = Net("VREF")
vout   = Net("VOUT")
vdd    = Net("VDD")
gnd    = Net("GND")
n_plus = Net("N_PLUS")
n_minus = Net("N_MINUS")

# Component templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors
r1 = R_0805(value="15k")   # VINN to +IN
r2 = R_0805(value="10k")   # +IN to VOUT
r3 = R_0805(value="15k")   # VINP to -IN
r4 = R_0805(value="10k")   # -IN to VREF

# Decoupling capacitor
c1 = C_0805(value="100nF")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Op-amp connections
u1[1] += vout          # OUT
u1[2] += gnd           # V-
u1[3] += n_plus        # +IN
u1[4] += n_minus       # -IN
u1[5] += vdd           # V+

# Resistor network
r1[1] += vinn
r1[2] += n_plus
r2[1] += n_plus
r2[2] += vout
r3[1] += vinp
r3[2] += n_minus
r4[1] += n_minus
r4[2] += vref

# Decoupling
c1[1] += vdd
c1[2] += gnd

ERC()
