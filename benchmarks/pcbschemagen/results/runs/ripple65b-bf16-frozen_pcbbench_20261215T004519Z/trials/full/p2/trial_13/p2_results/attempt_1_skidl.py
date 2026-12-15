from skidl import *

# ---------- Nets ----------
vin   = Net("VIN")        # 400 V high-voltage bus input
outp  = Net("OUTP")       # Isolated differential output (+)
outn  = Net("OUTN")       # Isolated differential output (-)

vdd1  = Net("VDD1")       # Primary-side supply (external)
gnd1  = Net("GND1")       # Primary-side ground
vdd2  = Net("VDD2")       # Secondary-side supply (external)
gnd2  = Net("GND2")       # Secondary-side ground (isolated)

# ---------- Passives ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-voltage resistor divider: 400 V -> ~0.4 V (1000:1)
r1 = R_0805(value="2.2M")   # Upper leg
r2 = R_0805(value="2.2k")   # Lower leg

vin  += r1[1]
r1[2] += r2[1]
r2[2] += gnd1

# Divider output filter capacitor (primary side)
c_filt = C_0805(value="100nF")
r2[1] += c_filt[1]
c_filt[2] += gnd1

# ---------- Isolated amplifier ----------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1               # VDD1  - primary supply
u1[2] += r2[1]              # INP   - divider tap (0.4 V)
u1[3] += gnd1               # INN   - primary ground reference
u1[4] += gnd1               # GND1  - primary ground
u1[5] += gnd2               # GND2  - secondary ground (isolated)
u1[6] += outn               # OUTN  - differential output (-)
u1[7] += outp               # OUTP  - differential output (+)
u1[8] += vdd2               # VDD2  - secondary supply

# ---------- Decoupling (100 nF on every supply pair) ----------
c1 = C_0805(value="100nF")  # VDD1 / GND1 decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")  # VDD2 / GND2 decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
