from skidl import *

# ============================================================
# PT100 RTD Digital Temperature Converter with MAX31865
# ============================================================

# ---------------- Input / Output Nets ----------------
rtdin_p = Net("RTDIN+")
rtdin_n = Net("RTDIN-")
vdd     = Net("VDD")
gnd     = Net("GND")
sclk    = Net("SCLK")
mosi    = Net("MOSI")
cs      = Net("CS")
miso    = Net("MISO")

# ---------------- MAX31865 IC ----------------
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power connections
u1[20] += vdd    # VDD  - Analog supply (3.3V)
u1[19] += vdd    # DVDD - Digital supply (3.3V)
u1[10] += gnd    # GND  - Analog ground
u1[15] += gnd    # DGND - Digital ground
u1[16] += gnd    # GND  - Analog ground
u1[21] += gnd    # GND  - Analog ground

# SPI connections
u1[11] += mosi   # SDI  - SPI data input (MOSI)
u1[12] += sclk   # SCLK - SPI clock input
u1[13] += cs     # CS   - SPI chip select (active low)
u1[14] += miso   # SDO  - SPI data output (MISO) -> filtered

# 4-wire RTD connections (Kelvin sensing)
u1[7]  += rtdin_p  # RTDIN+ - Sense positive
u1[8]  += rtdin_n  # RTDIN- - Sense negative
u1[5]  += rtdin_p  # FORCE+ - Drive positive
u1[9]  += rtdin_n  # FORCE- - Drive negative

# ---------------- Reference Resistor ----------------
# Precision reference resistor between REFIN+ and REFIN-
r_ref = Part("test", "R", value="1k", footprint="test:R_0805")
u1[2] += r_ref[1]   # REFIN+
r_ref[2] += u1[3]   # REFIN-

# ---------------- Unused Pins (NC) ----------------
u1[1]  += NC   # BIAS
u1[4]  += NC   # ISENSOR
u1[6]  += NC   # FORCE2
u1[17] += NC   # NC
u1[18] += NC   # DRDY

# ---------------- Decoupling Capacitor ----------------
# 100nF between VDD and GND for supply noise suppression
c_dec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_dec[1] += vdd
c_dec[2] += gnd

# ---------------- MISO Output Filtering (RC Low-Pass) ----------------
# Series resistor then shunt capacitor forms a low-pass filter
r_filt = Part("test", "R", value="100", footprint="test:R_0805")
r_filt[1] += u1[14]   # SDO -> series R
r_filt[2] += miso     # -> MISO node

c_filt = Part("test", "C", value="100nF", footprint="test:C_0805")
c_filt[1] += miso     # Shunt cap to GND
c_filt[2] += gnd

# ---------------- CS Pull-up ----------------
# 10k pull-up keeps CS high (inactive) when host is not driving
r_cs = Part("test", "R", value="10k", footprint="test:R_0805")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
