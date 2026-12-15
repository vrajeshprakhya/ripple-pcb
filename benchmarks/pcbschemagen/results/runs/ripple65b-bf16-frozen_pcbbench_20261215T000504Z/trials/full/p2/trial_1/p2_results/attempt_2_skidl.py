from skidl import *

# ============================================================
# Isolated Voltage Sensing Front-End
#   400V input  ->  resistor divider  ->  AMC1350  ->  3.3V diff out
# ============================================================

# ---------------- Nets ----------------
vin  = Net("VIN")     # 400V high-voltage input
vdd1 = Net("VDD1")    # Primary-side isolated supply (external)
gnd1 = Net("GND1")    # Primary-side ground reference (external)
vdd2 = Net("VDD2")    # Secondary-side isolated supply (3.3V, external)
gnd2 = Net("GND2")    # Secondary-side ground
outp = Net("OUTP")    # Isolated differential output (+)
outn = Net("OUTN")    # Isolated differential output (-)

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Passive components ----------------
# Resistor divider: 400V -> ~0.4V (ratio 1000:1)
r1 = R_0805(value="1M")     # Top leg (high side)
r2 = R_0805(value="1k")     # Bottom leg (low side)

# Input RC filter
r3 = R_0805(value="10k")    # Series filter resistor
c3 = C_0805(value="100nF")  # Filter capacitor to GND1

# Decoupling capacitors (100nF on every IC supply pair)
c1 = C_0805(value="100nF")  # VDD1 <-> GND1 (primary side)
c2 = C_0805(value="100nF")  # VDD2 <-> GND2 (secondary side)

# ---------------- Isolated amplifier ----------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# ---------------- Divider connections ----------------
vin  += r1[1]        # 400V bus to top of divider
r1[2] += r2[1]       # Divider midpoint
r2[2] += gnd1        # Divider bottom to primary ground

# ---------------- Input filter + amplifier inputs ----------------
r1[2] += r3[1]       # Divider output through series resistor
r3[2] += u1[2]       # Filter output to INP
c3[1] += u1[2]       # Filter cap from INP
c3[2] += gnd1        # Filter cap return to GND1
u1[3] += r2[2]       # INN to divider bottom (= GND1)

# ---------------- Power (isolated rails assumed external) ----------------
u1[1] += vdd1        # VDD1 (primary supply)
u1[4] += gnd1        # GND1 (primary ground)
u1[5] += gnd2        # GND2 (secondary ground)
u1[8] += vdd2        # VDD2 (secondary supply, 3.3V)

# ---------------- Isolated differential outputs ----------------
u1[7] += outp        # OUTP
u1[6] += outn        # OUTN

# ---------------- Decoupling ----------------
c1[1] += vdd1        # VDD1
c1[2] += gnd1        # GND1
c2[1] += vdd2        # VDD2
c2[2] += gnd2        # GND2

ERC()
