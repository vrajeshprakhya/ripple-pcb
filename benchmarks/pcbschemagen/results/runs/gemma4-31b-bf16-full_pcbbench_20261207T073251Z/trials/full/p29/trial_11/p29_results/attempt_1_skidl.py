from skidl import *

# Define nets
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

# IC instantiation
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power and Ground
u1[20] += vdd    # VDD
u1[19] += vdd    # DVDD
u1[10] += gnd    # GND1
u1[15] += gnd    # DGND
u1[16] += gnd    # GND2
u1[21] += gnd    # GND3

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# SPI Interface
u1[12] += sclk
u1[11] += mosi
u1[13] += cs
u1[14] += miso

# CS Pull-up
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# Reference Resistor (Rref = 430 Ohm for PT100)
r_ref = R_0805(value="430")
u1[2] += r_ref[1] # REFIN+
r_ref[2] += u1[3] # REFIN-

# RTD Connections (3-wire configuration)
# Filter resistors for RTDIN+ and RTDIN-
r_filt_p = R_0805(value="10")
r_filt_n = R_0805(value="10")

rtdin_p += r_filt_p[1]
r_filt_p[2] += u1[7] # RTDIN+

rtdin_n += r_filt_n[1]
r_filt_n[2] += u1[8] # RTDIN-

# Tie Force pins for 3-wire/4-wire support
u1[5] += u1[7]  # FORCE+ to RTDIN+
u1[6] += u1[7]  # FORCE2 to RTDIN+
u1[9] += u1[8]  # FORCE- to RTDIN-

# Differential filter capacitor
c_filt = C_0805(value="10nF")
c_filt[1] += u1[7]
c_filt[2] += u1[8]

# Unused Pins
u1[1] += NC     # BIAS
u1[4] += NC     # ISENSOR
u1[17] += NC    # NC
u1[18] += NC    # DRDY

ERC()
