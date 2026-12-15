from skidl import *

# ---------------- Nets ----------------
vdd     = Net("VDD")
gnd     = Net("GND")
sclk    = Net("SCLK")
mosi    = Net("MOSI")
miso    = Net("MISO")
cs      = Net("CS")
rtdin_p = Net("RTDIN+")
rtdin_n = Net("RTDIN-")
refin_p = Net("REFIN+")
refin_n = Net("REFIN-")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- MAX31865 ----------------
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power
u1[19] += vdd    # DVDD
u1[20] += vdd    # VDD (analog)
u1[10] += gnd    # GND1
u1[15] += gnd    # DGND
u1[16] += gnd    # GND2
u1[21] += gnd    # GND3

# SPI
u1[11] += mosi   # SDI / MOSI
u1[12] += sclk   # SCLK
u1[13] += cs     # CS (active low)
u1[14] += miso   # SDO / MISO

# RTD inputs
u1[7] += rtdin_p # RTDIN+
u1[8] += rtdin_n # RTDIN-
u1[2] += refin_p # REFIN+
u1[3] += refin_n # REFIN-

# Unused pins (all physically exist on the package)
u1[1]  += NC     # BIAS
u1[4]  += NC     # ISENSOR
u1[5]  += NC     # FORCE+
u1[6]  += NC     # FORCE2
u1[9]  += NC     # FORCE-
u1[17] += NC     # NC
u1[18] += NC     # DRDY

# ---------------- Decoupling (100nF per supply pin) ----------------
c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

c_dvdd = C_0805(value="100nF")
c_dvdd[1] += vdd
c_dvdd[2] += gnd

# ---------------- SPI chip-select pull-up ----------------
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# ---------------- Reference resistor (430 ohm) ----------------
r_ref = R_0805(value="430")
r_ref[1] += refin_p
r_ref[2] += refin_n

# ---------------- RC filtering on RTD inputs ----------------
r_f1 = R_0805(value="100")
r_f1[1] += rtdin_p
r_f1[2] += Net("RTDFILT_P")
c_f1 = C_0805(value="100nF")
c_f1[1] += Net("RTDFILT_P")
c_f1[2] += gnd
Net("RTDFILT_P") += u1[7]

r_f2 = R_0805(value="100")
r_f2[1] += rtdin_n
r_f2[2] += Net("RTDFILT_N")
c_f2 = C_0805(value="100nF")
c_f2[1] += Net("RTDFILT_N")
c_f2[2] += gnd
Net("RTDFILT_N") += u1[8]

ERC()
