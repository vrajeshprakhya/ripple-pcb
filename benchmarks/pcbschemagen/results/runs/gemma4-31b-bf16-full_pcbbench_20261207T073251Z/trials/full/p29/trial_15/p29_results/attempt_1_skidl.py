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
u1[20] += vdd   # VDD (Analog)
u1[19] += vdd   # DVDD (Digital)
u1[10] += gnd   # GND1
u1[15] += gnd   # DGND
u1[16] += gnd   # GND2
u1[21] += gnd   # GND3

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# SPI Interface
u1[12] += sclk  # SCLK
u1[11] += mosi  # SDI (MOSI)
u1[13] += cs    # CS
u1[14] += miso  # SDO (MISO)

# SPI CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# RTD Connections (3-wire configuration)
u1[7] += rtdin_p  # RTDIN+
u1[8] += rtdin_n  # RTDIN-
u1[5] += rtdin_p  # FORCE+ tied to RTDIN+
u1[9] += rtdin_n  # FORCE- tied to RTDIN-
u1[6] += NC       # FORCE2 (unused for 2-wire, but usually connected to 3rd wire)

# Reference Resistor (Rref = 430 Ohm for PT100)
r_ref = R_0805(value="430")
u1[2] += r_ref[1] # REFIN+
r_ref[2] += u1[3] # REFIN-

# Reference filtering (C_ref)
c_ref = C_0805(value="100nF")
c_ref[1] += u1[2]
c_ref[2] += u1[3]

# Unused Pins
u1[1] += NC       # BIAS
u1[4] += NC       # ISENSOR
u1[17] += NC      # NC
u1[18] += NC      # DRDY

ERC()
