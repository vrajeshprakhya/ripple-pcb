from skidl import *

# ---------------- Nets ----------------
ain   = Net("AIN")
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
cs    = Net("CS")
miso  = Net("MISO")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- ADC instance ----------------
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd    # DVDD
u1[2] += sclk   # SCLK
u1[3] += miso   # SDO -> MISO
u1[4] += cs     # CS (active low)
u1[5] += gnd    # AINM (single-ended: tie to GND)
u1[6] += ain    # AINP
u1[7] += vdd    # AVDD
u1[8] += gnd    # GND

# ---------------- RC antialiasing filter ----------------
r_in = R_0805(value="1k")
c_in = C_0805(value="100nF")
ain  += r_in[1]
r_in[2] += u1[6]
u1[6] += c_in[1]
c_in[2] += gnd

# ---------------- Reference decoupling (AVDD) ----------------
c_ref = C_0805(value="100nF")
vdd += c_ref[1]
c_ref[2] += gnd

# ---------------- Digital supply decoupling (DVDD) ----------------
c_dig = C_0805(value="100nF")
vdd += c_dig[1]
c_dig[2] += gnd

# ---------------- SPI chip-select pull-up ----------------
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

ERC()
