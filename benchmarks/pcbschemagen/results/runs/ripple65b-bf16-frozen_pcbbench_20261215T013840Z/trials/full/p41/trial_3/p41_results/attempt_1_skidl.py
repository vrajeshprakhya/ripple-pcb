from skidl import *

# ---------- Nets (signal + power domains) ----------
vdd1 = Net("VDD1")   # Side 1 supply (3.3V)
gnd1 = Net("GND1")   # Side 1 ground (primary domain)
vdd2 = Net("VDD2")   # Side 2 supply (3.3V, isolated)
gnd2 = Net("GND2")   # Side 2 ground (secondary domain, isolated from GND1)
sda1 = Net("SDA1")   # Side 1 I2C data
scl1 = Net("SCL1")   # Side 1 I2C clock
sda2 = Net("SDA2")   # Side 2 I2C data (isolated)
scl2 = Net("SCL2")   # Side 2 I2C clock (isolated)

# ---------- Digital isolator ----------
u1 = Part("test", "ADUM1250", footprint="test:ADUM1250")
u1[1] += vdd1        # VDD1
u1[2] += sda1        # SDA1
u1[3] += scl1        # SCL1
u1[4] += gnd1        # GND1
u1[5] += gnd2        # GND2
u1[6] += scl2        # SCL2
u1[7] += sda2        # SDA2
u1[8] += vdd2        # VDD2

# ---------- Decoupling capacitors (100nF per supply domain) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")   # Side 1 decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Side 2 decoupling
c2[1] += vdd2
c2[2] += gnd2

# ---------- I2C pull-up resistors (4.7k on both buses) ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

r_sda1 = R_0805(value="4.7k")   # Pull-up on SDA1 to VDD1
r_sda1[1] += vdd1
r_sda1[2] += sda1

r_scl1 = R_0805(value="4.7k")   # Pull-up on SCL1 to VDD1
r_scl1[1] += vdd1
r_scl1[2] += scl1

r_sda2 = R_0805(value="4.7k")   # Pull-up on SDA2 to VDD2
r_sda2[1] += vdd2
r_sda2[2] += sda2

r_scl2 = R_0805(value="4.7k")   # Pull-up on SCL2 to VDD2
r_scl2[1] += vdd2
r_scl2[2] += scl2

ERC()
