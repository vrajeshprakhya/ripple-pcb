from skidl import *

# Nets
vin = Net("VIN")
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")
outp = Net("OUTP")
outn = Net("OUTN")
vin_sense = Net("VIN_SENSE")

# AMC1350 isolated amplifier
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1          # VDD1
u1[2] += vin_sense     # INP
u1[3] += gnd1          # INN
u1[4] += gnd1          # GND1
u1[5] += gnd2          # GND2
u1[6] += outn          # OUTN
u1[7] += outp          # OUTP
u1[8] += vdd2          # VDD2

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# R1 = 910k (9 x 100k + 1 x 10k) in series
r1 = []
for i in range(9):
    r = R_0805(value="100k")
    r1.append(r)
r1_10 = R_0805(value="10k")
r1.append(r1_10)

# R2 = 1k
r2 = R_0805(value="1k")

# Connect series resistors: VIN -> R1 -> VIN_SENSE -> R2 -> GND1
vin += r1[0][1]
for i in range(len(r1) - 1):
    r1[i][2] += r1[i + 1][1]
r1[-1][2] += vin_sense
vin_sense += r2[1]
r2[2] += gnd1

# Decoupling capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1
c2[1] += vdd2
c2[2] += gnd2

ERC()
