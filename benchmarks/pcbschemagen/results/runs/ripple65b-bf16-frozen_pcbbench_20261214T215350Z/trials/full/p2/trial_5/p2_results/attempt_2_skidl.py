from skidl import *

# ---------------------------------------------------------------------------
# Nets
# ---------------------------------------------------------------------------
vin     = Net("VIN")       # 400 V high-voltage bus input
outp    = Net("OUTP")      # Isolated differential output (+)
outn    = Net("OUTN")      # Isolated differential output (-)
vdd1    = Net("VDD1")      # Primary-side supply (external, isolated)
vdd2    = Net("VDD2")      # Secondary-side supply (external, isolated)
gnd1    = Net("GND1")      # Primary-side ground  (high-voltage domain)
gnd2    = Net("GND2")      # Secondary-side ground (isolated domain)
vsense  = Net("VSENSE")    # Divider tap feeding INP

# ---------------------------------------------------------------------------
# Isolated amplifier (AMC1350, gain = 1 V/V)
#   Pin 1  = VDD1
#   Pin 2  = INP
#   Pin 3  = INN
#   Pin 4  = GND1
#   Pin 5  = GND2
#   Pin 6  = OUTN
#   Pin 7  = OUTP
#   Pin 8  = VDD2
# ---------------------------------------------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1     # VDD1
u1[2] += vsense   # INP  <- divider tap
u1[3] += gnd1     # INN  <- primary ground reference
u1[4] += gnd1     # GND1
u1[5] += gnd2     # GND2
u1[6] += outn     # OUTN
u1[7] += outp     # OUTP
u1[8] += vdd2     # VDD2

# ---------------------------------------------------------------------------
# Resistor divider: 400 V -> ~3.33 V
#   VIN -- r1 (1.2 MOhm) -- VSENSE -- r2 (10 kOhm) -- GND1
#   Ratio = 1.2 MOhm / 10 kOhm = 120  =>  400 V / 120 = 3.33 V
# ---------------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1.2M")
r2 = R_0805(value="10k")

vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd1

# ---------------------------------------------------------------------------
# Decoupling capacitors (100 nF) for each supply pair
# ---------------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")   # Primary-side decoupling
c2 = C_0805(value="100nF")   # Secondary-side decoupling

c1[1] += vdd1
c1[2] += gnd1
c2[1] += vdd2
c2[2] += gnd2

ERC()
