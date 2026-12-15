from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin   = Net("VIN")       # 400 V high-voltage bus input
vdd1  = Net("VDD1")      # Primary-side supply (external)
gnd1  = Net("GND1")      # Primary-side ground
vdd2  = Net("VDD2")      # Secondary-side supply (external)
gnd2  = Net("GND2")      # Secondary-side ground
outp  = Net("OUTP")      # Isolated differential output (+)
outn  = Net("OUTN")      # Isolated differential output (-)
div   = Net("DIV_MID")   # Divider output node

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Resistor divider: 400 V -> ~0.44 V
#   Ratio = 1.1k / (1M + 1.1k) ~ 1/909
#   V_div = 400 * 1.1k / 1.0011M ~ 0.4395 V
#   V_out = 0.4395 V * 7.5 (AMC1350 gain) ~ 3.3 V differential
# ------------------------------------------------------------------
r1 = R_0805(value="1M")   # Upper leg
r2 = R_0805(value="1.1k") # Lower leg

vin   += r1[1]
r1[2] += r2[1]
r2[2] += gnd1
r1[2] += div              # Divider tap

# ------------------------------------------------------------------
# Isolated amplifier AMC1350
#   Pin 1: VDD1   Pin 2: INP   Pin 3: INN   Pin 4: GND1
#   Pin 5: GND2   Pin 6: OUTN  Pin 7: OUTP  Pin 8: VDD2
# ------------------------------------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

u1[1] += vdd1             # Primary supply
u1[2] += div              # INP = divider output
u1[3] += gnd1             # INN = primary ground (differential reference)
u1[4] += gnd1             # Primary ground
u1[5] += gnd2             # Secondary ground
u1[6] += outn             # OUTN
u1[7] += outp             # OUTP
u1[8] += vdd2             # Secondary supply

# ------------------------------------------------------------------
# Decoupling capacitors (100 nF) for the isolated amplifier
# ------------------------------------------------------------------
c1 = C_0805(value="100nF") # Primary side
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF") # Secondary side
c2[1] += vdd2
c2[2] += gnd2

ERC()
