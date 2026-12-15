from skidl import *

# ---------------- Nets ----------------
vdd  = Net("VDD")
gnd  = Net("GND")
ain  = Net("AIN")
sclk = Net("SCLK")
cs   = Net("CS")
miso = Net("MISO")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- RC Antialiasing Filter ----------------
# Series resistor and shunt capacitor to GND
r_filter = R_0805(value="10k")
c_filter = C_0805(value="100nF")

ain += r_filter[1]
r_filter[2] += c_filter[1]
c_filter[2] += gnd

# ---------------- ADS7042 ADC ----------------
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd          # DVDD
u1[2] += sclk         # SCLK
u1[3] += miso         # SDO (MISO output)
u1[4] += cs           # CS (active low)
u1[5] += gnd          # AINM (single-ended: to GND)
u1[6] += r_filter[2]  # AINP (filtered input)
u1[7] += vdd          # AVDD
u1[8] += gnd          # GND

# ---------------- Decoupling Capacitors ----------------
# 100nF decoupling for DVDD (pin 1)
c_dvdd = C_0805(value="100nF")
c_dvdd[1] += vdd
c_dvdd[2] += gnd

# 100nF decoupling for AVDD / reference (pin 7)
c_avdd = C_0805(value="100nF")
c_avdd[1] += vdd
c_avdd[2] += gnd

# ---------------- SPI Chip Select Pull-up ----------------
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
