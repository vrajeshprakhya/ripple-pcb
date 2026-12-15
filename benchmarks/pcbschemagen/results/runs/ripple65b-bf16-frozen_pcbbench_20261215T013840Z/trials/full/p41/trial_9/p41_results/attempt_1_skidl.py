from skidl import *

# Define nets (input and output nodes)
vdd1 = Net("VDD1")
gnd1 = Net("GND1")
vdd2 = Net("VDD2")
gnd2 = Net("GND2")
sda1 = Net("SDA1")
scl1 = Net("SCL1")
sda2 = Net("SDA2")
scl2 = Net("SCL2")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate ADUM1250 isolator
u1 = Part("test", "ADUM1250", footprint="test:ADUM1250")
u1[1] += vdd1   # VDD1
u1[2] += sda1   # SDA1
u1[3] += scl1   # SCL1
u1[4] += gnd1   # GND1
u1[5] += gnd2   # GND2
u1[6] += scl2   # SCL2
u1[7] += sda2   # SDA2
u1[8] += vdd2   # VDD2

# Decoupling capacitors (100nF) on both sides
c1 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

# Pull-up resistors (4.7k) on primary side
r1 = R_0805(value="4.7k")
r1[1] += vdd1
r1[2] += sda1

r2 = R_0805(value="4.7k")
r2[1] += vdd1
r2[2] += scl1

# Pull-up resistors (4.7k) on secondary side
r3 = R_0805(value="4.7k")
r3[1] += vdd2
r3[2] += sda2

r4 = R_0805(value="4.7k")
r4[1] += vdd2
r4[2] += scl2

ERC()
