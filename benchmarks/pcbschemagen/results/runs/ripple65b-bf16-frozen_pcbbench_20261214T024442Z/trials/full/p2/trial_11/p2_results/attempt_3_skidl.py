from skidl import *

# ------------------------------------------------------------------
# Nets — two isolated domains, never tied together
# ------------------------------------------------------------------
vin  = Net("VIN")     # 400 V high-voltage bus input
outp = Net("OUTP")    # Isolated differential output (+)
outn = Net("OUTN")    # Isolated differential output (-)

vdd1 = Net("VDD1")    # Primary-side supply (external)
gnd1 = Net("GND1")    # Primary-side ground  (external)
vdd2 = Net("VDD2")    # Secondary-side supply (external)
gnd2 = Net("GND2")    # Secondary-side ground (external)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# High-voltage resistor divider: 400 V -> ~0.4 V
#   R1 (top) = 1 MΩ, R2 (bottom) = 1 kΩ  -> ratio = 1000
# ------------------------------------------------------------------
r1 = R_0805(value="1M")     # VIN -> tap
r2 = R_0805(value="1k")     # tap -> GND1

vin  += r1[1]
r1[2] += r2[1]
r2[2] += gnd1

# Small RC filter at the divider tap (fc ~ 1.6 kHz with r2)
c_f = C_0805(value="100nF")
r1[2] += c_f[1]
c_f[2] += gnd1

# ------------------------------------------------------------------
# Isolated amplifier: AMC1350 (fixed gain = 8)
#   INP - INN = 0.4 V  ->  OUTP - OUTN = 3.2 V differential
# ------------------------------------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

u1[1] += vdd1       # VDD1 (primary supply)
u1[2] += r1[2]      # INP  <- divider tap
u1[3] += gnd1       # INN  -> primary ground
u1[4] += gnd1       # GND1 (primary ground)
u1[5] += gnd2       # GND2 (secondary ground)
u1[6] += outn       # OUTN -> isolated differential output (-)
u1[7] += outp       # OUTP -> isolated differential output (+)
u1[8] += vdd2       # VDD2 (secondary supply)

# ------------------------------------------------------------------
# 100 nF decoupling on every IC supply pair
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")   # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
