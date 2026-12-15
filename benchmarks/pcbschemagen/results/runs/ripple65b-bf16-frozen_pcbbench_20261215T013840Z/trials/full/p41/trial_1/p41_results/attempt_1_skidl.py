from skidl import *

# ------------------------------------------------------------------
# Nets (signal / power rails)
# ------------------------------------------------------------------
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")
sda1 = Net("SDA1")
scl1 = Net("SCL1")
sda2 = Net("SDA2")
scl2 = Net("SCL2")

# ------------------------------------------------------------------
# Isolator IC
# ------------------------------------------------------------------
u1 = Part("test", "ADUM1250", footprint="test:ADUM1250")
u1[1] += vdd1        # VDD1
u1[2] += sda1        # SDA1
u1[3] += scl1        # SCL1
u1[4] += gnd1        # GND1
u1[5] += gnd2        # GND2
u1[6] += scl2        # SCL2
u1[7] += sda2        # SDA2
u1[8] += vdd2        # VDD2

# ------------------------------------------------------------------
# Decoupling capacitors (100 nF on each side)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

c1[1] += vdd1
c1[2] += gnd1

c2[1] += vdd2
c2[2] += gnd2

# ------------------------------------------------------------------
# I2C pull-up resistors (4.7 k on each side)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="4.7k")   # SDA1 pull-up
r2 = R_0805(value="4.7k")   # SCL1 pull-up
r3 = R_0805(value="4.7k")   # SDA2 pull-up
r4 = R_0805(value="4.7k")   # SCL2 pull-up

vdd1 += r1[1], r2[1]
sda1 += r1[2]
scl1 += r2[2]

vdd2 += r3[1], r4[1]
sda2 += r3[2]
scl2 += r4[2]

ERC()
