from skidl import *

# ==================== Nets ====================
vin   = Net("VIN")
outp  = Net("OUTP")
outn  = Net("OUTN")
vdd1  = Net("VDD1")   # primary-side supply (external)
gnd1  = Net("GND1")   # primary-side ground
vdd2  = Net("VDD2")   # secondary-side supply (external)
gnd2  = Net("GND2")   # secondary-side ground

# ==================== Passive Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Voltage Divider: 400V -> ~0.44V ====================
# Ratio ~911:1  (R_top = 9.1M, R_bot = 10k)
r_top = R_0805(value="9.1M")
r_bot = R_0805(value="10k")

vin   += r_top[1]
r_top[2] += r_bot[1]      # junction -> feeds INP
r_bot[2] += gnd1          # bottom -> GND1 (INN reference)

# ==================== Isolated Amplifier (AMC1350) ====================
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1             # VDD1 - primary supply
u1[2] += r_top[2]         # INP  - divider junction
u1[3] += r_bot[2]         # INN  - divider bottom (GND1)
u1[4] += gnd1             # GND1 - primary ground
u1[5] += gnd2             # GND2 - secondary ground
u1[6] += outn             # OUTN - isolated differential output (-)
u1[7] += outp             # OUTP - isolated differential output (+)
u1[8] += vdd2             # VDD2 - secondary supply

# ==================== Decoupling Capacitors ====================
c1 = C_0805(value="100nF")   # primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
