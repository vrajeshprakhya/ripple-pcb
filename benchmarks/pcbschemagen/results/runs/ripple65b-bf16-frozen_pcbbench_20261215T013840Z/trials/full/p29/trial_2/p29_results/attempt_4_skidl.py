from skidl import *

# ============================================================
#  PT100 RTD Digital Temperature Converter (MAX31865 + SPI)
# ============================================================

# ---------------- Nets ----------------
vdd     = Net("VDD")        # 3.3V supply
gnd     = Net("GND")        # Ground
rtdin_p = Net("RTDIN+")     # External PT100 input (+)
rtdin_n = Net("RTDIN-")     # External PT100 input (-)
sclk    = Net("SCLK")       # SPI clock input
mosi    = Net("MOSI")       # SPI data input (to MAX31865 SDI)
cs      = Net("CS")         # SPI chip select (active low)
miso    = Net("MISO")       # SPI data output (from MAX31865 SDO)

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Reference Resistor (430 ohm for PT100) ----------------
r_ref = R_0805(value="430")

# ---------------- MAX31865 ----------------
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Current source / reference network
u1[1]  += r_ref[1]          # BIAS      -> R_REF
u1[2]  += r_ref[2]          # REFIN+    <- R_REF
u1[3]  += gnd               # REFIN-    -> GND

# Unused analog pins
u1[4]  += NC                # ISENSOR
u1[6]  += NC                # FORCE2 (only for 3/4-wire)

# 2-wire RTD connections (FORCE tied to RTDIN)
u1[5]  += rtdin_p           # FORCE+    -> RTDIN+
u1[7]  += rtdin_p           # RTDIN+    -> RTDIN+
u1[8]  += rtdin_n           # RTDIN-    -> RTDIN-
u1[9]  += rtdin_n           # FORCE-    -> RTDIN-

# Power / ground (all GND pins share one net - no isolation)
u1[10] += gnd               # GND1  (analog)
u1[15] += gnd               # DGND  (digital)
u1[16] += gnd               # GND2  (analog)
u1[19] += vdd               # DVDD  (digital supply)
u1[20] += vdd               # VDD   (analog supply)
u1[21] += gnd               # GND3  (analog)

# SPI interface
u1[11] += mosi              # SDI   <- MOSI
u1[12] += sclk              # SCLK  <- SCLK
u1[13] += cs                # CS    <- CS (active low)
u1[14] += miso              # SDO   -> MISO

# Unused / optional pins
u1[17] += NC                # NC
u1[18] += NC                # DRDY (polled via SPI instead)

# ---------------- Decoupling Capacitors ----------------
# 100nF on each supply pin (per design rule)
c_vdd  = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

c_dvdd = C_0805(value="100nF")
c_dvdd[1] += vdd
c_dvdd[2] += gnd

# Bulk decoupling
c_bulk = C_0805(value="10uF")
c_bulk[1] += vdd
c_bulk[2] += gnd

# ---------------- Input Filtering on RTD lines ----------------
c_rtd_p = C_0805(value="1uF")
c_rtd_p[1] += rtdin_p
c_rtd_p[2] += gnd

c_rtd_n = C_0805(value="1uF")
c_rtd_n[1] += rtdin_n
c_rtd_n[2] += gnd

ERC()
