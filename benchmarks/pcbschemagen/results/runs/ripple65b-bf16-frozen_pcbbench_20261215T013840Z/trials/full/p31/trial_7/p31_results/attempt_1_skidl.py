from skidl import *

# ---- Nets ----
AIN  = Net("AIN")
VDD  = Net("VDD")
GND  = Net("GND")
SCLK = Net("SCLK")
CS   = Net("CS")
MISO = Net("MISO")

# ---- Passive templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- ADS7042 ADC ----
# Pin map: 1=DVDD, 2=SCLK, 3=SDO(MISO), 4=CS, 5=AINM, 6=AINP, 7=AVDD, 8=GND
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += VDD    # DVDD
u1[2] += SCLK   # SPI clock input
u1[3] += MISO   # SPI data output
u1[4] += CS     # SPI chip select (active low)
u1[5] += GND    # AINM -> GND for single-ended
u1[6] += AIN    # AINP -> analog input
u1[7] += VDD    # AVDD
u1[8] += GND    # Ground

# ---- RC antialiasing filter on analog input ----
# AIN -> r1 -> AINP, with c1 from AINP to GND
r1 = R_0805(value="10k")
c1 = C_0805(value="100nF")

AIN  += r1[1]
r1[2] += u1[6]
u1[6] += c1[1]
c1[2] += GND

# ---- Reference / supply decoupling (100nF at each supply pin) ----
# AVDD decoupling
c_avdd = C_0805(value="100nF")
u1[7] += c_avdd[1]
c_avdd[2] += GND

# DVDD decoupling
c_dvdd = C_0805(value="100nF")
u1[1] += c_dvdd[1]
c_dvdd[2] += GND

# ---- SPI chip-select pull-up (10k to VDD when idle) ----
r_cs = R_0805(value="10k")
VDD += r_cs[1]
CS  += r_cs[2]

ERC()
