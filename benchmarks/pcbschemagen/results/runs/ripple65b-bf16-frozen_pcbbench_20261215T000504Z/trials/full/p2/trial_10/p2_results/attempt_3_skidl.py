from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin  = Net("VIN")      # 400 V input bus
vdd1 = Net("VDD1")     # Primary-side isolated supply (external)
gnd1 = Net("GND1")     # Primary-side ground
vdd2 = Net("VDD2")     # Secondary-side isolated supply (external)
gnd2 = Net("GND2")     # Secondary-side ground (isolated)
outp = Net("OUTP")     # Differential output +
outn = Net("OUTN")     # Differential output -
vdiv = Net("VDIV")     # Divider midpoint

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Primary-side resistor divider: 400 V -> ~3.17 V
#   VDIV = 400 * 12k / (1.5M + 12k) ~= 3.17 V
# ------------------------------------------------------------------
r1 = R_0805(value="1.5M")
r2 = R_0805(value="12k")

vin  += r1[1]
r1[2] += vdiv
vdiv += r2[1]
r2[2] += gnd1

# Divider noise filter (with r2 -> ~132 Hz LPF)
c_div = C_0805(value="100nF")
vdiv  += c_div[1]
c_div[2] += gnd1

# ------------------------------------------------------------------
# Isolated amplifier AMC1350 (1:1, +/-275 V input common-mode)
# ------------------------------------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1        # VDD1
u1[2] += vdiv        # INP  <- divider output
u1[3] += gnd1        # INN  <- primary ground reference
u1[4] += gnd1        # GND1
u1[5] += gnd2        # GND2 (secondary ground)
u1[6] += outn        # OUTN
u1[7] += outp        # OUTP
u1[8] += vdd2        # VDD2

# ------------------------------------------------------------------
# 100 nF decoupling for every supply pair
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")   # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
