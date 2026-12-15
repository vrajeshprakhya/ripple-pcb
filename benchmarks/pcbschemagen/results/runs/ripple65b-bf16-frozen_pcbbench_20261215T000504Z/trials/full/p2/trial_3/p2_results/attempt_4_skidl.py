from skidl import *

# ============================================================
# Isolated Voltage Sensing Front-End using AMC1350
# Input:  VIN  (up to 400 V)
# Output: OUTP / OUTN  (3.3 V differential)
# ============================================================

# ---------------- Nets ----------------
vin    = Net("VIN")        # High-voltage input (400 V max)
vdd1   = Net("VDD1")       # Primary-side supply (external, isolated)
gnd1   = Net("GND1")       # Primary-side ground (external, isolated)
vdd2   = Net("VDD2")       # Secondary-side supply (external, isolated)
gnd2   = Net("GND2")       # Secondary-side ground (external, isolated)
outp   = Net("OUTP")       # Isolated differential output +
outn   = Net("OUTN")       # Isolated differential output -
mid    = Net("DIV_MID")    # Divider midpoint

# ---------------- Resistor divider: 400 V -> ~3.3 V ----------------
# Vout = VIN * Rbot / (Rtop + Rbot)
# 400 * 1k / (120k + 1k) = 3.306 V
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_top = R_0805(value="120k")
r_bot = R_0805(value="1k")

vin      += r_top[1]
r_top[2] += mid
mid      += r_bot[1]
r_bot[2] += gnd1

# ---------------- AMC1350 isolated amplifier ----------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1    # VDD1  (primary supply)
u1[2] += mid     # INP   (input +)
u1[3] += gnd1    # INN   (input -)
u1[4] += gnd1    # GND1  (primary ground)
u1[5] += gnd2    # GND2  (secondary ground)
u1[6] += outn    # OUTN  (output -)
u1[7] += outp    # OUTP  (output +)
u1[8] += vdd2    # VDD2  (secondary supply)

# ---------------- 100 nF decoupling per IC supply domain ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")   # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
