from skidl import *

# Nets
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")
sda1 = Net("SDA1")
scl1 = Net("SCL1")
sda2 = Net("SDA2")
scl2 = Net("SCL2")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# I2C isolator
u1 = Part("test", "ADUM1250", footprint="test:ADUM1250")
u1[1] += vdd1
u1[2] += sda1
u1[3] += scl1
u1[4] += gnd1
u1[5] += gnd2
u1[6] += scl2
u1[7] += sda2
u1[8] += vdd2

# Decoupling capacitors
c1 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

# I2C pull-up resistors on side 1
r1 = R_0805(value="4.7k")
r1[1] += vdd1
r1[2] += sda1

r2 = R_0805(value="4.7k")
r2[1] += vdd1
r2[2] += scl1

# I2C pull-up resistors on side 2
r3 = R_0805(value="4.7k")
r3[1] += vdd2
r3[2] += sda2

r4 = R_0805(value="4.7k")
r4[1] += vdd2
r4[2] += scl2

ERC()
