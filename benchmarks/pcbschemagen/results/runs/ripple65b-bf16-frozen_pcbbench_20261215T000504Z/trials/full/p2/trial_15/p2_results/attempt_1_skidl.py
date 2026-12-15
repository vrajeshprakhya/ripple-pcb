from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin   = Net("VIN")     # 400V high-voltage bus input
outp  = Net("OUTP")    # Isolated differential output (+)
outn  = Net("OUTN")    # Isolated differential output (-)

vdd1  = Net("VDD1")    # Primary-side supply (external, isolated)
gnd1  = Net("GND1")    # Primary-side ground  (external, isolated)
vdd2  = Net("VDD2")    # Secondary-side supply (external, isolated)
gnd2  = Net("GND2")    # Secondary-side ground (external, isolated)

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Primary-side voltage divider: 400V -> ~0.40V  (ratio ~1000:1)
#   VIN --- R1 ---+--- R2 --- GND1
#                 |
#                 +--- INP (AMC1350)
# ------------------------------------------------------------------
r1 = R_0805(value="1M")   # Top resistor
r2 = R_0805(value="1k")   # Bottom resistor

vin  += r1[1]
r1[2] += r2[1]
r2[2] += gnd1

# ------------------------------------------------------------------
# AMC1350 isolated amplifier
#   Pin 1: VDD1   Pin 5: GND2
#   Pin 2: INP    Pin 6: OUTN
#   Pin 3: INN    Pin 7: OUTP
#   Pin 4: GND1   Pin 8: VDD2
# ------------------------------------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

u1[1] += vdd1          # VDD1 (primary supply)
u1[2] += r1[2]         # INP  = divider tap (~0.40V)
u1[3] += gnd1          # INN  = primary ground reference
u1[4] += gnd1          # GND1 (primary ground)
u1[5] += gnd2          # GND2 (secondary ground)
u1[6] += outn          # OUTN (differential output -)
u1[7] += outp          # OUTP (differential output +)
u1[8] += vdd2          # VDD2 (secondary supply)

# ------------------------------------------------------------------
# Decoupling capacitors (100nF) on each isolated supply pair
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")   # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
