from skidl import *

# Define nets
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

# Power connections
u1[19] += vdd  # DVDD
u1[20] += vdd  # VDD

# Ground connections - ensuring all GND pins are connected to avoid ERC errors
u1[10] += gnd  # GND (Analog ground GND1)
u1[15] += gnd  # DGND (Digital ground)
u1[16] += gnd  # GND (Analog ground GND2)
u1[21] += gnd  # GND (Analog ground GND3)

# Decoupling capacitors (100nF for each supply pin)
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd
c_dec2[2] += gnd

# Reference Resistor (Rref = 430 Ohm for PT100)
r_ref = R_0805(value="430")
u1[2] += r_ref[1]  # REFIN+
r_ref[2] += u1[3]  # REFIN-

# Bias connection: BIAS pin provides current to the reference resistor
u1[1] += u1[2]     # BIAS to REFIN+

# RTD Input connections (3-wire configuration)
u1[7] += rtd_in_plus  # RTDIN+
u1[5] += rtd_in_plus  # FORCE+
u1[8] += rtd_in_minus  # RTDIN-
u1[9] += rtd_in_minus  # FORCE-
u1[6] += rtd_in_minus  # FORCE2

# SPI Interface
u1[11] += mosi  # SDI
u1[12] += sclk  # SCLK
u1[13] += cs    # CS
u1[14] += miso  # SDO

# SPI CS Pull-up resistor (10k)
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# Unused pins marked as NC
u1[4] += NC     # ISENSOR
u1[17] += NC    # NC
u1[18] += NC    # DRDY

# RTD Input Filtering (10nF capacitor to GND)
c_filt = C_0805(value="10nF")
c_filt[1] += rtd_in_plus
c_filt[2] += gnd

ERC()
