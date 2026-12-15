from skidl import *

# ---------- Nets ----------
vin   = Net("VIN")
vdd   = Net("VDD")
gnd   = Net("GND")
vref  = Net("VREF")
vout  = Net("VOUT")
vout1 = Net("VOUT1")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- VREF = VDD/2 bias network ----------
r_ref1 = R_0805(value="100k")
r_ref2 = R_0805(value="100k")
c_ref  = C_0805(value="10uF")

vdd   += r_ref1[1]
r_ref1[2] += vref
vref  += r_ref2[1]
r_ref2[2] += gnd
vref  += c_ref[1]
c_ref[2] += gnd

# ---------- Stage 1: Sallen-Key LPF ----------
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout1          # OUT
u1[2] += gnd            # V-
u1[5] += vdd            # V+
u1[3] += vin            # +IN  (AC-coupled input)
u1[4] += gnd            # -IN  (placeholder, reconnected below)

c1 = C_0805(value="100nF")
r1 = R_0805(value="10k")
c2 = C_0805(value="100nF")
r3 = R_0805(value="100k")

vin   += c1[1]
c1[2] += u1[3]          # +IN
u1[3] += r1[1]          # +IN to R1 (feedback)
r1[2] += u1[1]          # R1 to OUT
u1[1] += vout1          # OUT to VOUT1
u1[4] += c2[1]          # -IN through C2
c2[2] += u1[1]          # C2 to OUT
u1[4] += r3[1]          # -IN DC path
r3[2] += vref           # R3 to VREF

# ---------- Stage 2: Sallen-Key LPF ----------
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[1] += vout           # OUT
u2[2] += gnd            # V-
u2[5] += vdd            # V+
u2[3] += vin            # +IN  (placeholder, reconnected below)
u2[4] += gnd            # -IN  (placeholder, reconnected below)

c3 = C_0805(value="100nF")
r4 = R_0805(value="10k")
c4 = C_0805(value="100nF")
r6 = R_0805(value="100k")

vout1 += c3[1]
c3[2] += u2[3]          # +IN
u2[3] += r4[1]          # +IN to R4 (feedback)
r4[2] += u2[1]          # R4 to OUT
u2[1] += vout           # OUT to VOUT
u2[4] += c4[1]          # -IN through C4
c4[2] += u2[1]          # C4 to OUT
u2[4] += r6[1]          # -IN DC path
r6[2] += vref           # R6 to VREF

# ---------- Decoupling capacitors ----------
c_u1 = C_0805(value="100nF")
c_u1[1] += vdd
c_u1[2] += gnd

c_u2 = C_0805(value="100nF")
c_u2[1] += vdd
c_u2[2] += gnd

ERC()
