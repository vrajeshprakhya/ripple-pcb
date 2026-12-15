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

# IC instantiation
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power and Ground
u1[19] += vdd  # DVDD
u1[20] += vdd  # VDD
u1[10] += gnd  # GND (Analog GND1)
u1[15] += gnd  # DGND (Digital GND)
u1[16] += gnd  # GND (Analog GND2)
u1[21] += gnd  # GND (Analog GND3)

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# SPI Interface
u1[12] += sclk
u1[11] += mosi
u1[13] += cs
u1[14] += miso

# SPI CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# RTD Connections (3-wire configuration)
u1[7] += rtdin_p
u1[8] += rtdin_n
u1[5] += rtdin_p  # FORCE+
u1[6] += rtdin_p  # FORCE2
u1[9] += rtdin_n  # FORCE-

# Reference Resistor (Rref = 430 Ohm for PT100)
r_ref = R_0805(value="430")
u1[2] += r_ref[1] # REFIN+
r_ref[2] += u1[3] # REFIN-
u1[3] += rtdin_n  # REFIN- connected to RTDIN-

# Unused Pins
u1[1] += NC    # BIAS
u1[4] += NC    # ISENSOR
u1[17] += NC   # NC
u1[18] += NC   # DRDY

ERC()
