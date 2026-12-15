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

# ---- ADUM1250 bidirectional I2C isolator ----
u1 = Part("test", "ADUM1250", footprint="test:ADUM1250")
u1[1] += VDD1   # Side 1 supply
u1[2] += SDA1   # Side 1 I2C data (bidirectional)
u1[3] += SCL1   # Side 1 I2C clock (bidirectional)
u1[4] += GND1   # Side 1 ground
u1[5] += GND2   # Side 2 ground
u1[6] += SCL2   # Side 2 I2C clock (bidirectional)
u1[7] += SDA2   # Side 2 I2C data (bidirectional)
u1[8] += VDD2   # Side 2 supply

# ---- Decoupling capacitors (100nF per supply domain) ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")   # Primary-side decoupling
c2 = C_0805(value="100nF")   # Secondary-side decoupling
c1[1] += VDD1
c1[2] += GND1
c2[1] += VDD2
c2[2] += GND2

# ---- I2C pull-ups, primary side ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="4.7k")    # SDA1 pull-up
r2 = R_0805(value="4.7k")    # SCL1 pull-up
r1[1] += VDD1
r1[2] += SDA1
r2[1] += VDD1
r2[2] += SCL1

# ---- I2C pull-ups, secondary side ----
r3 = R_0805(value="4.7k")    # SDA2 pull-up
r4 = R_0805(value="4.7k")    # SCL2 pull-up
r3[1] += VDD2
r3[2] += SDA2
r4[1] += VDD2
r4[2] += SCL2

ERC()
