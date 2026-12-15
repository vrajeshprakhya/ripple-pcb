from skidl import *

# ---------------- Nets ----------------
vin  = Net("VIN")     # 400 V high-voltage bus input
outp = Net("OUTP")    # Isolated differential output (+)
outn = Net("OUTN")    # Isolated differential output (-)

# Isolated supply rails (assumed provided externally)
vdd1 = Net("VDD1")    # Primary-side supply
gnd1 = Net("GND1")    # Primary-side ground (high-voltage reference)
vdd2 = Net("VDD2")    # Secondary-side supply
gnd2 = Net("GND2")    # Secondary-side ground (isolated)

# ---------------- Voltage divider: 400 V -> ~3.3 V ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="4.7M")   # Top leg
r2 = R_0805(value="39k")    # Bottom leg

vin += r1[1]
r1[2] += r2[1]
r2[2] += gnd1

# ---------------- Isolated amplifier AMC1350 ----------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1      # VDD1 (primary supply)
u1[2] += r1[2]     # INP  (divider tap ~3.3 V)
u1[3] += gnd1      # INN  (primary ground reference)
u1[4] += gnd1      # GND1 (primary ground)
u1[5] += gnd2      # GND2 (secondary ground)
u1[6] += outn      # OUTN (isolated differential output -)
u1[7] += outp      # OUTP (isolated differential output +)
u1[8] += vdd2      # VDD2 (secondary supply)

# ---------------- 100 nF decoupling on every IC supply pair ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")   # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
