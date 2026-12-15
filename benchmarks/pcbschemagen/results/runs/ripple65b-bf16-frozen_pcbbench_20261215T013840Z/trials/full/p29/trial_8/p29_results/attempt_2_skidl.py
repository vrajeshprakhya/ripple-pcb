from skidl import *

# ============================================================
# Nets (input / output / internal)
# ============================================================
rtdin_p = Net("RTDIN+")     # RTD input positive (external PT100)
rtdin_n = Net("RTDIN-")     # RTD input negative (external PT100)
vdd     = Net("VDD")        # 3.3V supply
gnd     = Net("GND")        # common ground
sclk    = Net("SCLK")       # SPI clock input
mosi    = Net("MOSI")       # SPI data input
cs      = Net("CS")         # SPI chip select (active low)
miso    = Net("MISO")       # SPI data output

refin_p = Net("REFIN+")     # MAX31865 reference input positive
refin_n = Net("REFIN-")     # MAX31865 reference input negative

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MAX31865 - RTD-to-digital converter with SPI
# ============================================================
u1 = Part("test", "MAX31865", footprint="test:MAX31865")

# ---- Power (analog + digital) ----
u1[19] += vdd       # DVDD - digital supply
u1[20] += vdd       # VDD  - analog supply
u1[15] += gnd       # DGND - digital ground
u1[10] += gnd       # GND1 - analog ground
u1[16] += gnd       # GND2 - analog ground
u1[21] += gnd       # GND3 - analog ground

# ---- RTD inputs (2-wire configuration) ----
u1[7]  += rtdin_p   # RTDIN+
u1[8]  += rtdin_n   # RTDIN-

# ---- SPI interface ----
u1[11] += mosi      # SDI (SPI data input / MOSI)
u1[12] += sclk      # SCLK (SPI clock)
u1[13] += cs        # CS  (SPI chip select, active low)
u1[14] += miso      # SDO (SPI data output / MISO)

# ---- Reference inputs ----
u1[2] += refin_p    # REFIN+
u1[3] += refin_n    # REFIN-

# ---- Unused pins ----
u1[1]  += NC        # BIAS (not used in 2-wire mode)
u1[4]  += NC        # ISENSOR
u1[5]  += NC        # FORCE+
u1[6]  += NC        # FORCE2
u1[9]  += NC        # FORCE-
u1[17] += NC        # NC
u1[18] += NC        # DRDY (unused)

# ============================================================
# Reference resistor for PT100 (430 ohm, ratiometric reference)
# ============================================================
r_ref = R_0805(value="430")
r_ref[1] += refin_p
r_ref[2] += refin_n

# ============================================================
# Decoupling capacitors
# ============================================================
# 100nF on analog VDD
c_vdd = C_0805(value="100nF")
c_vdd[1] += u1[20]
c_vdd[2] += gnd

# 100nF on digital DVDD
c_dvdd = C_0805(value="100nF")
c_dvdd[1] += u1[19]
c_dvdd[2] += gnd

# Bulk decoupling on VDD
c_bulk = C_0805(value="10uF")
c_bulk[1] += vdd
c_bulk[2] += gnd

# ============================================================
# RTD input filtering (100nF to GND on each RTD line)
# ============================================================
c_filt_p = C_0805(value="100nF")
c_filt_p[1] += rtdin_p
c_filt_p[2] += gnd

c_filt_n = C_0805(value="100nF")
c_filt_n[1] += rtdin_n
c_filt_n[2] += gnd

# ============================================================
# SPI chip select pull-up (10k to VDD)
# ============================================================
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
