from skidl import *

# Define nets
vdd     = Net("VDD")
gnd     = Net("GND")
rtdin_p = Net("RTDIN+")
rtdin_n = Net("RTDIN-")
sclk    = Net("SCLK")
mosi    = Net("MOSI")
cs      = Net("CS")
miso    = Net("MISO")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate MAX31865
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power connections
u1[20] += vdd   # VDD
u1[19] += vdd   # DVDD
u1[10] += gnd   # GND
u1[16] += gnd   # GND
u1[21] += gnd   # GND
u1[15] += gnd   # DGND

# SPI connections
u1[11] += mosi  # SDI
u1[12] += sclk  # SCLK
u1[13] += cs    # CS
u1[14] += miso  # SDO

# RTD sensor connections
u1[7] += rtdin_p  # RTDIN+
u1[8] += rtdin_n  # RTDIN-

# Reference resistor (1k between REFIN+ and REFIN-)
r_ref = R_0805(value="1k")
u1[2] += r_ref[1]  # REFIN+
u1[3] += r_ref[2]  # REFIN-

# Decoupling capacitors (100nF each)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

# Filtering capacitors on RTD inputs (100nF to GND)
c_filt1 = C_0805(value="100nF")
c_filt1[1] += rtdin_p
c_filt1[2] += gnd

c_filt2 = C_0805(value="100nF")
c_filt2[1] += rtdin_n
c_filt2[2] += gnd

# CS pull-up resistor (10k to VDD)
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# Mark unused pins as NC
u1[1]  += NC   # BIAS
u1[4]  += NC   # ISENSOR
u1[5]  += NC   # FORCE+
u1[6]  += NC   # FORCE2
u1[9]  += NC   # FORCE-
u1[17] += NC   # NC
u1[18] += NC   # DRDY

ERC()
