from skidl import *

# ---------- Nets ----------
vin  = Net("VIN")       # 400 V high-voltage input
outp = Net("OUTP")      # isolated differential output +
outn = Net("OUTN")      # isolated differential output -
vdd1 = Net("VDD1")      # primary-side supply (externally provided)
gnd1 = Net("GND1")      # primary-side ground (externally provided)
vdd2 = Net("VDD2")      # secondary-side supply (externally provided)
gnd2 = Net("GND2")      # secondary-side ground (externally provided)
mid  = Net("MID")       # resistor-divider midpoint

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Resistor divider: 400 V -> ~33.36 V ----------
# R1 = 100k from VIN to midpoint, R2 = 9.1k from midpoint to GND1
r1 = R_0805(value="100k")
r2 = R_0805(value="9.1k")

vin  += r1[1]
r1[2] += mid
mid  += r2[1]
r2[2] += gnd1

# ---------- Decoupling capacitors (100 nF per supply pair) ----------
c1 = C_0805(value="100nF")   # primary-side decoupling VDD1-GND1
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # secondary-side decoupling VDD2-GND2
c2[1] += vdd2
c2[2] += gnd2

# ---------- Divider midpoint filter ----------
c3 = C_0805(value="100nF")   # midpoint to primary ground
c3[1] += mid
c3[2] += gnd1

# ---------- Isolated amplifier: AMC1350 ----------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1    # VDD1  - primary supply
u1[2] += mid     # INP   - sense +
u1[3] += gnd1    # INN   - sense - (primary reference)
u1[4] += gnd1    # GND1  - primary ground
u1[5] += gnd2    # GND2  - secondary ground
u1[6] += outn    # OUTN  - differential output -
u1[7] += outp    # OUTP  - differential output +
u1[8] += vdd2    # VDD2  - secondary supply

ERC()
