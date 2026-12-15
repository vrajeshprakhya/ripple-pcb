from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
miso = Net("MISO")
rtd_in_p = Net("RTDIN+")
rtd_in_n = Net("RTDIN-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power and Ground
u1[20] += vdd    # VDD (Analog)
u1[19] += vdd    # DVDD (Digital)
u1[10] += gnd    # GND1
u1[15] += gnd    # DGND
u1[16] += gnd    # GND2
u1[21] += gnd    # GND3

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# SPI Interface
u1[12] += sclk   # SCLK
u1[11] += mosi   # SDI
u1[13] += cs     # CS
u1[14] += miso   # SDO

# CS Pull-up resistor
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# RTD Connections (3-wire configuration)
u1[7] += rtd_in_p  # RTDIN+
u1[8] += rtd_in_n  # RTDIN-
u1[5] += rtd_in_p  # FORCE+
u1[9] += rtd_in_n  # FORCE-
u1[6] += rtd_in_n  # FORCE2

# Reference Resistor and Filter
r_ref = R_0805(value="430")
u1[2] += r_ref[1]  # REFIN+
r_ref[2] += u1[3]  # REFIN-

c_ref = C_0805(value="10nF")
c_ref[1] += u1[2]  # REFIN+
c_ref[2] += u1[3]  # REFIN-

# Unused pins
u1[1] += NC       # BIAS
u1[4] += NC       # ISENSOR
u1[17] += NC      # NC
u1[18] += NC      # DRDY

ERC()
