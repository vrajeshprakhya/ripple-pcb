from skidl import *

# =========================================================
#  PT100 RTD Digital Temperature Converter (MAX31865 + SPI)
# =========================================================

# ---------------- Nets ----------------
vdd     = Net("VDD")        # 3.3V supply
gnd     = Net("GND")        # Ground
rtdin_p = Net("RTDIN+")     # External PT100 input (+)
rtdin_n = Net("RTDIN-")     # External PT100 input (-)
sclk    = Net("SCLK")       # SPI clock (input)
mosi    = Net("MOSI")       # SPI MOSI (input)
cs      = Net("CS")         # SPI chip select (input, active low)
miso    = Net("MISO")       # SPI MISO (output)

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- MAX31865 ----------------
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power: analog + digital supplies and all grounds
u1[20] += vdd   # VDD  (analog supply)
u1[19] += vdd   # DVDD (digital supply)
u1[10] += gnd   # GND  (analog)
u1[15] += gnd   # DGND (digital)
u1[16] += gnd   # GND
u1[21] += gnd   # GND

# ---------------- Decoupling (100nF each) ----------------
c_analog = C_0805(value="100nF")
c_analog[1] += u1[20]   # VDD
c_analog[2] += u1[10]   # GND

c_digital = C_0805(value="100nF")
c_digital[1] += u1[19]  # DVDD
c_digital[2] += u1[15]  # DGND

# ---------------- SPI interface ----------------
u1[11] += mosi          # SDI  (MOSI)
u1[12] += sclk          # SCLK
u1[13] += cs            # CS   (active low)
u1[14] += miso          # SDO  (MISO)

# CS pull-up (10k) so line idles high when host absent
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# ---------------- Reference resistor (4.3k) ----------------
# Ratiometric reference across REFIN+/REFIN- for PT100
r_ref = R_0805(value="4.3k")
r_ref[1] += u1[2]       # REFIN+
r_ref[2] += u1[3]       # REFIN-

# ---------------- 2-Wire RTD drive connections ----------------
# 2-wire mode: FORCE+/BIAS to RTDIN+, FORCE- to RTDIN-
u1[5] += rtdin_p        # FORCE+
u1[1] += rtdin_p        # BIAS
u1[9] += rtdin_n        # FORCE-

# ---------------- Input filtering (RC low-pass) ----------------
# RTDIN+ : external node -> 100R -> pin 7, with 100nF to GND
r_f1 = R_0805(value="100")
c_f1 = C_0805(value="100nF")
r_f1[1] += rtdin_p
r_f1[2] += u1[7]        # RTDIN+
c_f1[1] += r_f1[2]
c_f1[2] += gnd

# RTDIN- : external node -> 100R -> pin 8, with 100nF to GND
r_f2 = R_0805(value="100")
c_f2 = C_0805(value="100nF")
r_f2[1] += rtdin_n
r_f2[2] += u1[8]        # RTDIN-
c_f2[1] += r_f2[2]
c_f2[2] += gnd

# ---------------- Unused pins (NC) ----------------
u1[4]  += NC   # ISENSOR
u1[6]  += NC   # FORCE2 (not used in 2-wire mode)
u1[17] += NC   # NC
u1[18] += NC   # DRDY (polled via SPI status instead)

ERC()
