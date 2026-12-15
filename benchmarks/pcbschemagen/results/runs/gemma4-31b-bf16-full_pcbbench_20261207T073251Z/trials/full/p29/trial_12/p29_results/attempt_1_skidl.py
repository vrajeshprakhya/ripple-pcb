from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
miso = Net("MISO")
rtdin_p = Net("RTDIN+")
rtdin_n = Net("RTDIN-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC Instance
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power and Ground
u1[19] += vdd  # DVDD
u1[20] += vdd  # VDD
u1[10] += gnd  # GND1
u1[15] += gnd  # DGND
u1[21] += gnd  # GND3

# Decoupling Capacitors
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd
c_dec2[2] += gnd

# SPI Interface
u1[12] += sclk
u1[11] += mosi
u1[13] += cs
u1[14] += miso

# CS Pull-up
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# RTD Connections (3-wire setup)
u1[7] += rtdin_p  # RTDIN+
u1[8] += rtdin_n  # RTDIN-
u1[5] += rtdin_p  # FORCE+
u1[6] += rtdin_p  # FORCE2
u1[9] += rtdin_n  # FORCE-

# RTD Filtering
c_filt1 = C_0805(value="100nF")
c_filt1[1] += rtdin_p
c_filt1[2] += gnd

c_filt2 = C_0805(value="100nF")
c_filt2[1] += rtdin_n
c_filt2[2] += gnd

# Reference Resistor Circuit
# Rref is connected between REFIN+ and REFIN-
# REFIN- is connected to GND
r_ref = R_0805(value="430") 
u1[2] += r_ref[1] # REFIN+
r_ref[2] += u1[3] # REFIN-
u1[3] += gnd      # REFIN- to GND

# Bias connection
u1[1] += u1[2]    # BIAS to REFIN+

# Unused Pins
u1[4] += NC       # ISENSOR
u1[17] += NC      # NC
u1[18] += NC      # DRDY

ERC()
