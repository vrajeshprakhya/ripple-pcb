from skidl import *

# --- Nets ---
vin     = Net("VIN")        # High-voltage input (400 V)
gnd_pri = Net("GND1")       # Primary-side ground (high-voltage domain)
vdd1    = Net("VDD1")       # Primary-side supply for AMC1350 (external)
gnd_sec = Net("GND2")       # Secondary-side ground (isolated domain)
vdd2    = Net("VDD2")       # Secondary-side supply for AMC1350 (external)
outp    = Net("OUTP")       # Isolated differential output +
outn    = Net("OUTN")       # Isolated differential output -

# --- Passive templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Isolated amplifier ---
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

# --- Divider resistors: R_top = 100k + 10k + 10k = 120k, R_bottom = 1k ---
r_top1 = R_0805(value="100k")
r_top2 = R_0805(value="10k")
r_top3 = R_0805(value="10k")
r_bot  = R_0805(value="1k")

# --- Decoupling capacitors ---
c1 = C_0805(value="100nF")   # VDD1 to GND1
c2 = C_0805(value="100nF")   # VDD2 to GND2

# --- Divider connections ---
vin     += r_top1[1]
r_top1[2] += r_top2[1]
r_top2[2] += r_top3[1]
r_top3[2] += r_bot[1]
r_bot[2]  += gnd_pri
r_bot[1]  += u1[2]           # INP

# --- INN to primary ground ---
u1[3] += gnd_pri

# --- Supplies ---
u1[1] += vdd1                # VDD1
u1[4] += gnd_pri             # GND1
u1[8] += vdd2                # VDD2
u1[5] += gnd_sec             # GND2

# --- Outputs ---
u1[7] += outp                # OUTP
u1[6] += outn                # OUTN

# --- Decoupling ---
c1[1] += vdd1
c1[2] += gnd_pri
c2[1] += vdd2
c2[2] += gnd_sec

ERC()
