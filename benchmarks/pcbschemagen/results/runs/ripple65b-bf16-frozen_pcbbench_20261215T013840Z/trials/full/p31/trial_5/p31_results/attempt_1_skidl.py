from skidl import *

# ---- Nets ----
ain  = Net("AIN")
vdd  = Net("VDD")
gnd  = Net("GND")
sclk = Net("SCLK")
cs   = Net("CS")
miso = Net("MISO")

# ---- Passive templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- ADC instance ----
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd    # DVDD
u1[2] += sclk   # SCLK
u1[3] += miso   # SDO -> MISO
u1[4] += cs     # CS (active low)
u1[5] += gnd    # AINM (single-ended)
u1[6] += ain    # AINP
u1[7] += vdd    # AVDD
u1[8] += gnd    # GND

# ---- Digital supply decoupling (DVDD pin 1) ----
c_dvdd = C_0805(value="100nF")
c_dvdd[1] += vdd
c_dvdd[2] += gnd

# ---- Analog supply / reference decoupling (AVDD pin 7) ----
c_avdd = C_0805(value="100nF")
c_avdd[1] += vdd
c_avdd[2] += gnd

# Bulk reference decoupling
c_ref = C_0805(value="10uF")
c_ref[1] += vdd
c_ref[2] += gnd

# ---- RC antialiasing filter on analog input ----
r_ain = R_0805(value="1k")
c_ain = C_0805(value="100nF")
ain += r_ain[1]
r_ain[2] += u1[6]
c_ain[1] += u1[6]
c_ain[2] += gnd

# ---- SPI chip select pull-up (10k to VDD when idle) ----
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

ERC()
