from skidl import *

# ---------- Nets ----------
vin   = Net("VIN")     # 400 V high-voltage bus input
outp  = Net("OUTP")    # Isolated differential output +
outn  = Net("OUTN")    # Isolated differential output -
vdd1  = Net("VDD1")    # Primary-side supply (external, assumed provided)
gnd1  = Net("GND1")    # Primary-side ground
vdd2  = Net("VDD2")    # Secondary-side supply (external, assumed provided)
gnd2  = Net("GND2")    # Secondary-side ground (isolated)

# ---------- Isolated amplifier ----------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1          # VDD1  primary-side supply
u1[2] += Net("INP")    # INP   input +
u1[3] += Net("INN")    # INN   input -
u1[4] += gnd1          # GND1  primary-side ground
u1[5] += gnd2          # GND2  secondary-side ground
u1[6] += outn          # OUTN  output -
u1[7] += outp          # OUTP  output +
u1[8] += vdd2          # VDD2  secondary-side supply

# ---------- Resistor divider (400 V -> ~0.44 V) ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="1M")    # Top divider resistor
r2 = R_0805(value="1.1k")  # Bottom divider resistor

vin  += r1[1]
r1[2] += u1[2]             # Divider tap -> INP
u1[3] += r2[1]             # INN -> bottom of divider
r2[2] += gnd1

# ---------- Decoupling capacitors (100 nF per IC supply) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF") # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF") # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
