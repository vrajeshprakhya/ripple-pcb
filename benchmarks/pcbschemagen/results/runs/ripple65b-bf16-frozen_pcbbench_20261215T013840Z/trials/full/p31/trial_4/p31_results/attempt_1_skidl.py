from skidl import *

# Nets
ain  = Net("AIN")
vdd  = Net("VDD")
gnd  = Net("GND")
sclk = Net("SCLK")
cs   = Net("CS")
miso = Net("MISO")

# ADC
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd      # DVDD
u1[2] += sclk     # SCLK
u1[3] += miso     # SDO / MISO
u1[4] += cs       # CS (active low)
u1[5] += gnd      # AINM -> GND (single-ended)
u1[6] += ain      # AINP
u1[7] += vdd      # AVDD
u1[8] += gnd      # GND

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Antialiasing RC filter
r_filter = R_0805(value="1k")
c_filter = C_0805(value="100nF")

ain += r_filter[1]
r_filter[2] += c_filter[1]
c_filter[2] += gnd
u1[6] += c_filter[1]

# CS pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
r_cs[2] += cs

# Reference (AVDD) decoupling
c_avdd = C_0805(value="100nF")
c_avdd[1] += u1[7]
c_avdd[2] += gnd

# Digital supply (DVDD) decoupling
c_dvdd = C_0805(value="100nF")
c_dvdd[1] += u1[1]
c_dvdd[2] += gnd

ERC()
