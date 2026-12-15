from skidl import *

# ---------------- Nets ----------------
vin   = Net("VIN")
vdd   = Net("VDD")
gnd   = Net("GND")
vref  = Net("VREF")
vout  = Net("VOUT")
n1    = Net("N1")   # +IN node (Sallen-Key input)
n2    = Net("N2")   # -IN node (Sallen-Key feedback)

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- VREF generation (VDD/2 = 1.65 V) ----------------
r3 = R_0805(value="100k")
r4 = R_0805(value="100k")
vdd  += r3[1]
r3[2] += r4[1]
r4[2] += gnd
r3[2] += vref

# VREF reservoir / bypass
c_vref = C_0805(value="10uF")
c_vref[1] += vref
c_vref[2] += gnd

# ---------------- Input RC stage (first pole) ----------------
r1 = R_0805(value="10k")
r1[1] += vin
r1[2] += n1

# AC shunt to VREF
c1 = C_0805(value="100nF")
c1[1] += n1
c1[2] += vref

# DC bias path for +IN to VREF
r_bias = R_0805(value="100k")
r_bias[1] += n1
r_bias[2] += vref

# ---------------- OPA328 op-amp ----------------
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[1] += vout          # OUT
u1[2] += gnd           # V-
u1[3] += n1            # +IN
u1[4] += n2            # -IN
u1[5] += vdd           # V+

# ---------------- Feedback RC stage (second pole) ----------------
r2 = R_0805(value="10k")
r2[1] += vout
r2[2] += n2

c2 = C_0805(value="100nF")
c2[1] += n2
c2[2] += vref

# ---------------- Supply decoupling (100 nF) ----------------
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

ERC()
