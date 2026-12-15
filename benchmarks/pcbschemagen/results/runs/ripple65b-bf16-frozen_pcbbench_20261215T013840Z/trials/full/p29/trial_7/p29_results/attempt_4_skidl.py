from skidl import *

# ---- All Nets (declared first) ----
vdd      = Net("VDD")
gnd      = Net("GND")
rtdin_p  = Net("RTDIN+")
rtdin_n  = Net("RTDIN-")
sclk     = Net("SCLK")
mosi     = Net("MOSI")
cs       = Net("CS")
miso     = Net("MISO")
rref_n   = Net("RREF_N")     # FORCE- / REFIN+ node
rtd_filt = Net("RTD_FILT")   # filtered RTDIN+ node

# ---- IC ----
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power pins
u1[20] += vdd   # VDD  (analog supply)
u1[19] += vdd   # DVDD (digital supply)
u1[10] += gnd   # GND1
u1[15] += gnd   # DGND
u1[16] += gnd   # GND2
u1[21] += gnd   # GND3

# SPI pins
u1[11] += mosi  # SDI (MOSI)
u1[12] += sclk  # SCLK
u1[13] += cs    # CS (active low)
u1[14] += miso  # SDO (MISO)

# RTD interface pins
u1[7]  += rtd_filt   # RTDIN+  (filtered)
u1[8]  += rtdin_n    # RTDIN-
u1[9]  += rref_n     # FORCE-

# Reference sense pins (2-wire config):
# REFIN+ senses the FORCE- node, REFIN- senses the RTDIN- node
u1[2]  += rref_n     # REFIN+  -> FORCE- node
u1[3]  += rtdin_n    # REFIN-  -> RTDIN- node

# Unused pins -> NC
u1[1]  += NC   # BIAS
u1[4]  += NC   # ISENSOR
u1[5]  += NC   # FORCE+
u1[6]  += NC   # FORCE2
u1[17] += NC   # NC
u1[18] += NC   # DRDY

# ---- Passives ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Reference resistor: FORCE- (pin 9) <-> RTDIN- (pin 8), 430 ohm for PT100
r_ref = R_0805(value="430")
r_ref[1] += u1[9]
r_ref[2] += u1[8]

# RC filter on RTDIN+: external RTDIN+ -> 100 ohm -> pin 7, with 100nF to GND
r_filt = R_0805(value="100")
r_filt[1] += rtdin_p
r_filt[2] += rtd_filt

c_filt = C_0805(value="100nF")
c_filt[1] += rtd_filt
c_filt[2] += gnd

# ---- Decoupling ----
# 100nF mandatory decoupling between VDD and GND
c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

# Bulk capacitance
c_bulk = C_0805(value="10uF")
c_bulk[1] += vdd
c_bulk[2] += gnd

# ---- SPI CS pull-up (10k to VDD) ----
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
