from skidl import *

# ---------------- Nets ----------------
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Op-amp (OPA328) ----------------
# Pin 1 = OUT, Pin 2 = V- (GND), Pin 3 = +IN,
# Pin 4 = -IN, Pin 5 = V+ (VDD)
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout
u1[2] += gnd
u1[3] += Net("IN_PLUS")   # +IN node
u1[4] += Net("IN_MINUS")  # -IN node
u1[5] += vdd

# ---------------- Differential amplifier resistors ----------------
# R1: VINP -> +IN  (20k)
r1 = R_0805(value="20k")
vinp += r1[1]
r1[2] += u1[3]

# R3: VINN -> -IN  (20k)
r3 = R_0805(value="20k")
vinn += r3[1]
r3[2] += u1[4]

# R2: VOUT -> -IN  (10k, feedback)
r2 = R_0805(value="10k")
vout += r2[1]
r2[2] += u1[4]

# R4: VREF -> +IN  (10k)
r4 = R_0805(value="10k")
vref += r4[1]
r4[2] += u1[3]

# ---------------- Decoupling capacitor ----------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
