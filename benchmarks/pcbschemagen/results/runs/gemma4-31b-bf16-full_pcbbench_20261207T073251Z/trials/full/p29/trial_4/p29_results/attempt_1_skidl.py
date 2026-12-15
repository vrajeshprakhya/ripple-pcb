from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
miso = Net("MISO")
rtd_in_plus = Net("RTDIN+")
rtd_in_minus = Net("RTDIN-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power and Ground
u1[20] += vdd   # VDD
u1[19] += vdd   # DVDD
u1[10] += gnd   # GND1
u1[15] += gnd   # DGND
u1[16] += gnd   # GND2
u1[21] += gnd   # GND3

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# SPI Interface
u1[12] += sclk  # SCLK
u1[11] += mosi  # SDI
u1[13] += cs    # CS
u1[14] += miso  # SDO

# CS Pull-up
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# RTD Connections (3-wire configuration)
u1[7] += rtd_in_plus    # RTDIN+
u1[5] += rtd_in_plus    # FORCE+
u1[8] += rtd_in_minus    # RTDIN-
u1[9] += rtd_in_minus    # FORCE-
u1[6] += rtd_in_minus    # FORCE2 (Connect to RTDIN- for 3-wire)

# Reference Resistor (Rref = 430 Ohm for PT100)
r_ref = R_0805(value="430")
u1[2] += r_ref[1]       # REFIN+
r_ref[2] += u1[3]       # REFIN-

# Reference Filter Capacitor
c_ref = C_0805(value="100nF")
c_ref[1] += u1[2]
c_ref[2] += u1[3]

# Unused Pins
u1[17] += NC    # NC
u1[18] += NC    # DRDY
u1[1] += NC     # BIAS (Internal/Not used for external net)
u1[4] += NC     # ISENSOR

ERC()
