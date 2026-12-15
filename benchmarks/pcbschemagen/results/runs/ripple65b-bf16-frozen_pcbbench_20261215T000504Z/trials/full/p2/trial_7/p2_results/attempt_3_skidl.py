from skidl import *

# ---------- Nets ----------
vin     = Net("VIN")       # 400 V high-voltage bus
vdd1    = Net("VDD1")      # Primary-side supply (external)
gnd1    = Net("GND1")      # Primary-side ground (high-voltage domain)
vdd2    = Net("VDD2")      # Secondary-side supply (external)
gnd2    = Net("GND2")      # Secondary-side ground (isolated domain)
outp    = Net("OUTP")      # Isolated differential output +
outn    = Net("OUTN")      # Isolated differential output -
div_mid = Net("DIV_MID")   # Divider midpoint (high-impedance node)

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Resistor Divider (Primary Side) ----------
# Top string: 8 x 100k + 1 x 47k = 847k
r1  = R_0805(value="100k")
r2  = R_0805(value="100k")
r3  = R_0805(value="100k")
r4  = R_0805(value="100k")
r5  = R_0805(value="100k")
r6  = R_0805(value="100k")
r7  = R_0805(value="100k")
r8  = R_0805(value="100k")
r9  = R_0805(value="47k")
# Bottom leg
r10 = R_0805(value="1k")

vin    += r1[1]
r1[2]  += r2[1]
r2[2]  += r3[1]
r3[2]  += r4[1]
r4[2]  += r5[1]
r5[2]  += r6[1]
r6[2]  += r7[1]
r7[2]  += r8[1]
r8[2]  += r9[1]
r9[2]  += div_mid
div_mid += r10[1]
r10[2] += gnd1

# ---------- Isolated Amplifier ----------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1     # VDD1 (primary supply)
u1[2] += div_mid  # INP  (divider midpoint)
u1[3] += gnd1     # INN  (primary ground reference)
u1[4] += gnd1     # GND1 (primary ground)
u1[5] += gnd2     # GND2 (secondary ground)
u1[6] += outn     # OUTN
u1[7] += outp     # OUTP
u1[8] += vdd2     # VDD2 (secondary supply)

# ---------- Decoupling Capacitors (100 nF per IC supply) ----------
c1 = C_0805(value="100nF")   # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
