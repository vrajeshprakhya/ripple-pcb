from skidl import *

# Define nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd = Net("VDD")
gnd = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors
r1 = R_0805(value="15k")      # VINP to +IN
r2 = R_0805(value="10k")      # +IN to VREF
r3 = R_0805(value="15k")      # VINN to -IN
r4 = R_0805(value="10k")      # -IN to VOUT
r_ref1 = R_0805(value="10k")  # VDD to VREF
r_ref2 = R_0805(value="10k")  # VREF to GND

# Decoupling capacitor
c1 = C_0805(value="100nF")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Differential amplifier connections
vinp += r1[1]
r1[2] += u1[3]                # +IN
u1[3] += r2[1]
r2[2] += vref

vinn += r3[1]
r3[2] += u1[4]                # -IN
u1[4] += r4[1]
r4[2] += u1[1]                # VOUT

u1[1] += vout

# VREF divider
vdd += r_ref1[1]
r_ref1[2] += vref
vref += r_ref2[1]
r_ref2[2] += gnd

# Op-amp power pins
u1[5] += vdd                  # V+
u1[2] += gnd                  # V-

# Decoupling
c1[1] += vdd
c1[2] += gnd

ERC()
