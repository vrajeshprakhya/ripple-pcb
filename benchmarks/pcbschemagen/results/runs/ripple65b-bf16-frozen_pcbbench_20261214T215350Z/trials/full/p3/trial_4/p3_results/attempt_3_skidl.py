from skidl import *

# ---------------- Nets ----------------
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Op-amp (OPA328) ----------------
# Pin 1 = OUT, Pin 2 = V-, Pin 3 = +IN, Pin 4 = -IN, Pin 5 = V+
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout
u1[2] += gnd
u1[5] += vdd

# ---------------- Differential amplifier network ----------------
# R1: VINP -> +IN  (10k)
r1 = R_0805(value="10k")
vinp += r1[1]
r1[2] += u1[3]

# R2: VREF -> +IN  (4.7k)
r2 = R_0805(value="4.7k")
vref += r2[1]
r2[2] += u1[3]

# R3: VINN -> -IN  (10k)  [matched with R1]
r3 = R_0805(value="10k")
vinn += r3[1]
r3[2] += u1[4]

# R4: VOUT -> -IN  (4.7k) [matched with R2]
# Gain = R4/R2 = 4.7k/10k = 0.47
r4 = R_0805(value="4.7k")
vout += r4[1]
r4[2] += u1[4]

# ---------------- Decoupling (100nF VDD <-> GND) ----------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
