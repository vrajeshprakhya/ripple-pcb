from skidl import *

# ============================================================
# Isolated Voltage Sensing Front-End
#   VIN (400 V)  ->  divider  ->  AMC1350  ->  OUTP/OUTN (3.3 V diff)
# ============================================================

# ---------------- Nets ----------------
vin   = Net("VIN")      # 400 V high-voltage bus input
outp  = Net("OUTP")     # Isolated differential output (+)
outn  = Net("OUTN")     # Isolated differential output (-)
gnd1  = Net("GND1")     # Primary-side ground (external isolated supply)
gnd2  = Net("GND2")     # Secondary-side ground (external isolated supply)
vdd1  = Net("VDD1")     # Primary-side supply (external isolated supply)
vdd2  = Net("VDD2")     # Secondary-side supply (external isolated supply)
div   = Net("DIV")      # Resistor divider tap node

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Resistor divider: 400 V -> ~0.44 V ----------------
# AMC1350 gain = 7.5 V/V; 3.3 V out requires 0.44 V in.
# Ratio = 0.44/400 = 0.0011  ->  R1 = 910k, R2 = 1k
r1 = R_0805(value="910k")     # VIN -> DIV (upper leg)
r2 = R_0805(value="1k")       # DIV -> GND1 (lower leg)

vin  += r1[1]
r1[2] += div
r2[1] += div
r2[2] += gnd1

# ---------------- Divider filter capacitor ----------------
# RC low-pass: fc ~ 1.6 kHz (R1||R2 ~ 1k, C = 100nF)
c1 = C_0805(value="100nF")
c1[1] += div
c1[2] += gnd1

# ---------------- Isolated amplifier: AMC1350 ----------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1     # VDD1  (primary supply)
u1[2] += div      # INP   (input +)
u1[3] += gnd1     # INN   (input -)
u1[4] += gnd1     # GND1  (primary ground)
u1[5] += gnd2     # GND2  (secondary ground)
u1[6] += outn     # OUTN  (output -)
u1[7] += outp     # OUTP  (output +)
u1[8] += vdd2     # VDD2  (secondary supply)

# ---------------- Decoupling capacitors (100nF each) ----------------
c2 = C_0805(value="100nF")   # Primary-side decoupling
c2[1] += vdd1
c2[2] += gnd1

c3 = C_0805(value="100nF")   # Secondary-side decoupling
c3[1] += vdd2
c3[2] += gnd2

ERC()
