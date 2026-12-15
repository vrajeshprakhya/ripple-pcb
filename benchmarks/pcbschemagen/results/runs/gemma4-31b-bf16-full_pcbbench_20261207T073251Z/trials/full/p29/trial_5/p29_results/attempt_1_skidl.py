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
u1[20] += vdd    # VDD
u1[19] += vdd    # DVDD
u1[10] += gnd    # GND1
u1[15] += gnd    # DGND
u1[16] += gnd    # GND2
u1[21] += gnd    # GND3

# Decoupling Capacitors
cvdd1 = C_0805(value="100nF")
cvdd1[1] += vdd
cvdd1[2] += gnd

cvdd2 = C_0805(value="100nF")
cvdd2[1] += vdd
cvdd2[2] += gnd

# SPI Interface
u1[12] += sclk
u1[11] += mosi
u1[13] += cs
u1[14] += miso

# CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# RTD Reference Resistor (Rref = 430 Ohm for PT100)
r_ref = R_0805(value="430")
u1[2] += r_ref[1] # REFIN+
u1[3] += r_ref[2] # REFIN-

# RTD Connections and Filtering
# Input nodes to IC
u1[7] += rtdin_p  # RTDIN+
u1[8] += rtdin_n  # RTDIN-

# Force pins tied to RTDIN for 2/3/4 wire flexibility
u1[5] += rtdin_p  # FORCE+
u1[9] += rtdin_n  # FORCE-

# Simple RC filter on RTD lines to GND
# RTDIN+ Filter
rf1 = R_0805(value="1k")
cf1 = C_0805(value="100nF")
rtdin_p += rf1[1]
rf1[2] += cf1[1]
cf1[2] += gnd

# RTDIN- Filter
rf2 = R_0805(value="1k")
cf2 = C_0805(value="100nF")
rtdin_n += rf2[1]
rf2[2] += cf2[1]
cf2[2] += gnd

# Unused pins
u1[1] += NC       # BIAS (Usually connected to Rref/RTD, but handled internally or via external)
u1[4] += NC       # ISENSOR
u1[6] += NC       # FORCE2
u1[17] += NC      # NC
u1[18] += NC      # DRDY

ERC()
