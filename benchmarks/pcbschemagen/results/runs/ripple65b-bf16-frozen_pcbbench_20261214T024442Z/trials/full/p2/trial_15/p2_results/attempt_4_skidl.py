from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin   = Net("VIN")          # 400 V high-voltage bus input
outp  = Net("OUTP")         # Isolated differential output (+)
outn  = Net("OUTN")         # Isolated differential output (-)
vdd1  = Net("VDD1")         # Primary-side supply (external)
gnd1  = Net("GND1")         # Primary-side ground
vdd2  = Net("VDD2")         # Secondary-side supply (external, isolated)
gnd2  = Net("GND2")         # Secondary-side ground (isolated)
vdiv  = Net("VDIV")         # Divider tap (~25.5 V)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Resistor divider: 400 V -> ~25.5 V (AMC1350 input)
#   VDIV = 400 * 150k / (2.2M + 150k) ~= 25.5 V
#   AMC1350 gain 1:8 -> ~3.2 V differential output
# ------------------------------------------------------------------
r1 = R_0805(value="2.2M")   # VIN -> VDIV
r2 = R_0805(value="150k")   # VDIV -> GND1

vin  += r1[1]
r1[2] += vdiv
r2[1] += vdiv
r2[2] += gnd1

# ------------------------------------------------------------------
# AMC1350 isolated amplifier
#   Pin 1: VDD1   Pin 2: INP    Pin 3: INN
#   Pin 4: GND1   Pin 5: GND2   Pin 6: OUTN
#   Pin 7: OUTP   Pin 8: VDD2
# ------------------------------------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1               # VDD1  (primary supply)
u1[2] += vdiv               # INP   (divider tap)
u1[3] += gnd1               # INN   (primary ground reference)
u1[4] += gnd1               # GND1  (primary ground)
u1[5] += gnd2               # GND2  (secondary ground, isolated)
u1[6] += outn               # OUTN  (differential output -)
u1[7] += outp               # OUTP  (differential output +)
u1[8] += vdd2               # VDD2  (secondary supply, isolated)

# ------------------------------------------------------------------
# 100 nF decoupling for every IC supply pin pair
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")  # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")  # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
