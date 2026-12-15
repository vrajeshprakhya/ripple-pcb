from skidl import *

# ============================================================
# Nets
# ============================================================
vin  = Net("VIN")    # 400 V high-voltage bus input
vdd1 = Net("VDD1")   # Primary-side supply (external, assumed provided)
gnd1 = Net("GND1")   # Primary-side ground  (external, assumed provided)
vdd2 = Net("VDD2")   # Secondary-side supply (external, isolated)
gnd2 = Net("GND2")   # Secondary-side ground (external, isolated)
vdiv = Net("VDIV")   # Divider output node
outp = Net("OUTP")   # Isolated differential output (+)
outn = Net("OUTN")   # Isolated differential output (-)

# ============================================================
# Part templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Components
# ============================================================
# Resistor divider: 400 V -> ~3.31 V
#   VDIV = 400 * 10k / (1.2M + 10k) = 3.306 V
r1 = R_0805(value="1.2M")   # VIN  -> VDIV
r2 = R_0805(value="10k")    # VDIV -> GND1

# 100 nF decoupling for the AMC1350 on BOTH supply domains
c1 = C_0805(value="100nF")  # VDD1 <-> GND1  (primary side)
c2 = C_0805(value="100nF")  # VDD2 <-> GND2  (secondary side)

# Isolated amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# ============================================================
# Connections
# ============================================================
# --- Divider ---
vin  += r1[1]
r1[2] += vdiv
vdiv += r2[1]
r2[2] += gnd1

# --- AMC1350 ---
u1[1] += vdd1   # VDD1  (primary supply)
u1[2] += vdiv   # INP   (divider output)
u1[3] += gnd1   # INN   (primary ground reference)
u1[4] += gnd1   # GND1  (primary ground)
u1[5] += gnd2   # GND2  (secondary ground)
u1[6] += outn   # OUTN  (differential output -)
u1[7] += outp   # OUTP  (differential output +)
u1[8] += vdd2   # VDD2  (secondary supply)

# --- Decoupling ---
c1[1] += vdd1
c1[2] += gnd1
c2[1] += vdd2
c2[2] += gnd2

ERC()
