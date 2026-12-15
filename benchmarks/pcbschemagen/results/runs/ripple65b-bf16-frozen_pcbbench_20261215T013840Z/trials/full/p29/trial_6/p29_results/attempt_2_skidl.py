from skidl import *

# ------------------------------------------------------------------
# Power and ground rails
# ------------------------------------------------------------------
vdd = Net("VDD")          # 3.3 V supply
gnd = Net("GND")          # system ground

# ------------------------------------------------------------------
# External interface nodes (as specified)
# ------------------------------------------------------------------
rtdin_p = Net("RTDIN+")   # PT100 input positive
rtdin_n = Net("RTDIN-")   # PT100 input negative
sclk_in = Net("SCLK")     # SPI clock input
mosi_in = Net("MOSI")     # SPI data input (to converter)
cs_in   = Net("CS")       # SPI chip select (active low)
miso    = Net("MISO")     # SPI data output (from converter)

# ------------------------------------------------------------------
# Internal nets
# ------------------------------------------------------------------
ref_p   = Net("REFIN+")   # reference resistor positive
ref_n   = Net("REFIN-")   # reference resistor negative
sclk_f  = Net("SCLK_F")   # filtered SCLK at IC pin
mosi_f  = Net("MOSI_F")   # filtered MOSI at IC pin

# ------------------------------------------------------------------
# MAX31865 RTD-to-digital converter
# ------------------------------------------------------------------
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# Power supplies
u1[20] += vdd             # VDD  (analog supply)
u1[19] += vdd             # DVDD (digital supply)

# Grounds (all tied to common GND)
u1[10] += gnd             # GND1 (analog)
u1[15] += gnd             # DGND (digital)
u1[16] += gnd             # GND2 (analog)
u1[21] += gnd             # GND3 (analog)

# RTD sensor interface (2-wire PT100)
u1[7]  += rtdin_p         # RTDIN+
u1[8]  += rtdin_n         # RTDIN-

# Reference inputs
u1[2]  += ref_p           # REFIN+
u1[3]  += ref_n           # REFIN-

# SPI interface
u1[11] += mosi_f          # SDI (MOSI from host)
u1[12] += sclk_f          # SCLK
u1[13] += cs_in           # CS  (active low)
u1[14] += miso            # SDO (MISO to host)

# Unused pins -> NC (do not exist / not used in 2-wire config)
u1[1]  += NC              # BIAS
u1[4]  += NC              # ISENSOR
u1[5]  += NC              # FORCE+
u1[6]  += NC              # FORCE2
u1[9]  += NC              # FORCE-
u1[17] += NC              # NC
u1[18] += NC              # DRDY

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Reference resistor: 430 ohm for PT100 (RREF = 4.3 x R0)
# ------------------------------------------------------------------
r_ref = R_0805(value="430")
r_ref[1] += ref_p
r_ref[2] += ref_n

# ------------------------------------------------------------------
# Decoupling: 100 nF on VDD and DVDD, plus 10 uF bulk
# ------------------------------------------------------------------
c_vdd  = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

c_dvdd = C_0805(value="100nF")
c_dvdd[1] += vdd
c_dvdd[2] += gnd

c_bulk = C_0805(value="10uF")
c_bulk[1] += vdd
c_bulk[2] += gnd

# ------------------------------------------------------------------
# SPI chip-select pull-up (10 kohm to VDD)
# ------------------------------------------------------------------
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs_in

# ------------------------------------------------------------------
# SPI input filtering: 100 ohm series + 100 nF shunt to GND
# ------------------------------------------------------------------
# SCLK filter
r_sclk = R_0805(value="100")
r_sclk[1] += sclk_in
r_sclk[2] += sclk_f

c_sclk = C_0805(value="100nF")
c_sclk[1] += sclk_f
c_sclk[2] += gnd

# MOSI filter
r_mosi = R_0805(value="100")
r_mosi[1] += mosi_in
r_mosi[2] += mosi_f

c_mosi = C_0805(value="100nF")
c_mosi[1] += mosi_f
c_mosi[2] += gnd

ERC()
