from skidl import *

# Nets
vdd  = Net("VDD")
gnd  = Net("GND")
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout       # OUT
u1[2] += gnd        # V-
u1[3] += Net("IN_P")  # +IN
u1[4] += Net("IN_N")  # -IN
u1[5] += vdd        # V+

# Decoupling capacitor for op-amp
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

# VREF divider: 10k / 10k from VDD to GND -> 1.65 V
rref_top = Part("test", "R", value="10k", footprint="test:R_0805")
rref_bot = Part("test", "R", value="10k", footprint="test:R_0805")
vdd  += rref_top[1]
rref_top[2] += vref
vref += rref_bot[1]
rref_bot[2] += gnd

# VREF decoupling
cref = Part("test", "C", value="100nF", footprint="test:C_0805")
cref[1] += vref
cref[2] += gnd

# Differential amplifier: R1=R3=1.5k, R2=R4=1k
# VINP -> R3 -> +IN ; VREF -> R4 -> +IN
# VINN -> R1 -> -IN ; VOUT -> R2 -> -IN
r1 = Part("test", "R", value="1.5k", footprint="test:R_0805")
r3 = Part("test", "R", value="1.5k", footprint="test:R_0805")
r2 = Part("test", "R", value="1k",  footprint="test:R_0805")
r4 = Part("test", "R", value="1k",  footprint="test:R_0805")

vinn += r1[1]
r1[2] += u1[4]

vinp += r3[1]
r3[2] += u1[3]

vref += r4[1]
r4[2] += u1[3]

vout += r2[1]
r2[2] += u1[4]

ERC()
