from skidl import *

# ---------- Nets / Power Rails ----------
vdd1 = Net("VDD1")   # Side 1 supply (3.3V)
gnd1 = Net("GND1")   # Side 1 ground (primary domain)
vdd2 = Net("VDD2")   # Side 2 supply (3.3V)
gnd2 = Net("GND2")   # Side 2 ground (secondary domain, isolated)

sda1 = Net("SDA1")   # Side 1 I2C data (bidirectional)
scl1 = Net("SCL1")   # Side 1 I2C clock (bidirectional)
sda2 = Net("SDA2")   # Side 2 I2C data (bidirectional)
scl2 = Net("SCL2")   # Side 2 I2C clock (bidirectional)

# ---------- Isolator IC ----------
u1 = Part("test", "ADUM1250", footprint="test:ADUM1250")
u1[1] += vdd1        # VDD1
u1[2] += sda1        # SDA1
u1[3] += scl1        # SCL1
u1[4] += gnd1        # GND1
u1[5] += gnd2        # GND2
u1[6] += scl2        # SCL2
u1[7] += sda2        # SDA2
u1[8] += vdd2        # VDD2

# ---------- Decoupling Capacitors (100nF per supply domain) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")   # Side 1 decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Side 2 decoupling
c2[1] += vdd2
c2[2] += gnd2

# ---------- I2C Pull-ups: Side 1 ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

r1 = R_0805(value="4.7k")    # SDA1 pull-up
vdd1 += r1[1]
sda1 += r1[2]

r2 = R_0805(value="4.7k")    # SCL1 pull-up
vdd1 += r2[1]
scl1 += r2[2]

# ---------- I2C Pull-ups: Side 2 ----------
r3 = R_0805(value="4.7k")    # SDA2 pull-up
vdd2 += r3[1]
sda2 += r3[2]

r4 = R_0805(value="4.7k")    # SCL2 pull-up
vdd2 += r4[1]
scl2 += r4[2]

ERC()
