from skidl import *

# ============================================================
#  Isolated Voltage Sensing Front-End  (400V -> 3.3V diff)
#  Divider + AMC1350 isolation amplifier
# ============================================================

# ---------- Nets ----------
vin   = Net("VIN")      # 400 V high-voltage input
outp  = Net("OUTP")     # Isolated differential output (+)
outn  = Net("OUTN")     # Isolated differential output (-)

# Isolated supply rails (assumed provided externally)
vdd1  = Net("VDD1")     # Primary-side supply (3.3 V)
gnd1  = Net("GND1")     # Primary-side ground
vdd2  = Net("VDD2")     # Secondary-side supply (3.3 V)
gnd2  = Net("GND2")     # Secondary-side ground

# ---------- Resistor divider: 400 V -> ~3.31 V ----------
# Ratio: R2/(R1+R2) = 10k/1.21M = 0.008264  ->  400V * 0.008264 = 3.306 V
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1.2M")    # Top leg (high-voltage side)
r2 = R_0805(value="10k")     # Bottom leg (to GND1)

vin  += r1[1]
r1[2] += r2[1]
r2[2] += gnd1

v_div = Net("V_DIV")
r1[2] += v_div
r2[1] += v_div

# ---------- Isolated amplifier (AMC1350) ----------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1     # VDD1  (primary supply)
u1[2] += v_div    # INP   (divider output)
u1[3] += gnd1     # INN   (primary ground reference)
u1[4] += gnd1     # GND1  (primary ground)
u1[5] += gnd2     # GND2  (secondary ground)
u1[6] += outn     # OUTN  (differential output -)
u1[7] += outp     # OUTP  (differential output +)
u1[8] += vdd2     # VDD2  (secondary supply)

# ---------- Decoupling capacitors (100 nF per IC supply pair) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")   # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

# ---------- Divider output filter ----------
c3 = C_0805(value="100nF")   # RC low-pass: fc = 1/(2*pi*10k*100n) ~ 159 Hz
c3[1] += v_div
c3[2] += gnd1

ERC()
