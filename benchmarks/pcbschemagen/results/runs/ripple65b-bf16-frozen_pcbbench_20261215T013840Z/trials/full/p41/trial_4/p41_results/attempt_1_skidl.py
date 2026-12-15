from skidl import *

# ---- Nets ----
VDD1 = Net("VDD1")
GND1 = Net("GND1")
VDD2 = Net("VDD2")
GND2 = Net("GND2")
SDA1 = Net("SDA1")
SCL1 = Net("SCL1")
SDA2 = Net("SDA2")
SCL2 = Net("SCL2")

# ---- Isolator IC ----
u1 = Part("test", "ADUM1250", footprint="test:ADUM1250")
u1[1] += VDD1   # VDD1
u1[2] += SDA1   # SDA1
u1[3] += SCL1   # SCL1
u1[4] += GND1   # GND1
u1[5] += GND2   # GND2
u1[6] += SCL2   # SCL2
u1[7] += SDA2   # SDA2
u1[8] += VDD2   # VDD2

# ---- Passive templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- Primary-side I2C pull-ups (SDA1, SCL1 to VDD1) ----
r1 = R_0805(value="4.7k")
r2 = R_0805(value="4.7k")
VDD1 += r1[1]
r1[2] += SDA1
VDD1 += r2[1]
r2[2] += SCL1

# ---- Secondary-side I2C pull-ups (SDA2, SCL2 to VDD2) ----
r3 = R_0805(value="4.7k")
r4 = R_0805(value="4.7k")
VDD2 += r3[1]
r3[2] += SDA2
VDD2 += r4[1]
r4[2] += SCL2

# ---- Decoupling: VDD1/GND1 ----
c1 = C_0805(value="100nF")
c1[1] += VDD1
c1[2] += GND1

# ---- Decoupling: VDD2/GND2 ----
c2 = C_0805(value="100nF")
c2[1] += VDD2
c2[2] += GND2

ERC()
