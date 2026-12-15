from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
ain   = Net("AIN")      # Analog input
vdd   = Net("VDD")      # 3.3V supply
gnd   = Net("GND")      # Ground
sclk  = Net("SCLK")     # SPI clock input
cs    = Net("CS")       # SPI chip select (active low)
miso  = Net("MISO")     # SPI data output
ainp  = Net("AINP")     # Filtered analog input to ADC

# ------------------------------------------------------------------
# IC: ADS7042 12-bit SPI ADC
#   Pin 1 = DVDD, 2 = SCLK, 3 = SDO(MISO), 4 = CS,
#   5 = AINM, 6 = AINP, 7 = AVDD, 8 = GND
# ------------------------------------------------------------------
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd            # DVDD
u1[2] += sclk           # SCLK
u1[3] += miso           # SDO -> MISO
u1[4] += cs             # CS (active low)
u1[5] += gnd            # AINM (single-ended)
u1[6] += ainp           # AINP
u1[7] += vdd            # AVDD
u1[8] += gnd            # GND

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Input RC antialiasing filter: AIN -> R -> AINP, C from AINP to GND
#   fc = 1/(2*pi*R*C) ~ 1.6 kHz with R=1k, C=100nF
# ------------------------------------------------------------------
r_f = R_0805(value="1k")
c_f = C_0805(value="100nF")

ain  += r_f[1]
r_f[2] += ainp
c_f[1] += ainp
c_f[2] += gnd

# ------------------------------------------------------------------
# Supply decoupling (also serves as reference decoupling for the
# internal 2.5V reference of the ADS7042)
# ------------------------------------------------------------------
c_dvdd = C_0805(value="100nF")
c_dvdd[1] += vdd
c_dvdd[2] += gnd

c_avdd = C_0805(value="100nF")
c_avdd[1] += vdd
c_avdd[2] += gnd

# ------------------------------------------------------------------
# SPI chip-select pull-up (10k to VDD when idle)
# ------------------------------------------------------------------
r_cs = Part("test", "R", value="10k", footprint="test:R_0805")
vdd += r_cs[1]
cs  += r_cs[2]

ERC()
