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
u1[16] += gnd  # GND2 (Fixed: previously unconnected)
u1[21] += gnd  # GND3

# Decoupling capacitors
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
vdd += r_cs[1]
cs += r_cs[2]

# Reference Resistor (430 Ohm for PT100)
r_ref = R_0805(value="430")
u1[2] += r_ref[1]  # REFIN+
u1[3] += r_ref[2]  # REFIN-

# Bias connection
u1[1] += u1[2]     # BIAS to REFIN+

# RTD Connections (3-wire configuration)
# Input filtering for RTDIN+
r_filt_p = R_0805(value="1k")
c_filt_p = C_0805(value="10nF")
rtdin_p += r_filt_p[1]
r_filt_p[2] += u1[7]    # RTDIN+
u1[7] += c_filt_p[1]
c_filt_p[2] += gnd

# Input filtering for RTDIN-
r_filt_n = R_0805(value="1k")
c_filt_n = C_0805(value="10nF")
rtdin_n += r_filt_n[1]
r_filt_n[2] += u1[8]    # RTDIN-
u1[8] += c_filt_n[1]
c_filt_n[2] += gnd

# Force pins for 3-wire stability
u1[5] += u1[7]  # FORCE+ to RTDIN+
u1[9] += u1[8]  # FORCE- to RTDIN-
u1[6] += u1[8]  # FORCE2 to RTDIN-

# Unused pins
u1[4] += NC     # ISENSOR
u1[17] += NC    # NC
u1[18] += NC    # DRDY

ERC()
