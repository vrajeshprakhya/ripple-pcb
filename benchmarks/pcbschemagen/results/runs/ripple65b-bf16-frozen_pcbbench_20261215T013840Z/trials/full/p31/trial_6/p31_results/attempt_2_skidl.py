from skidl import *

# Nets
ain   = Net("AIN")
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
cs    = Net("CS")
miso  = Net("MISO")
filt  = Net("FILT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ADC
u1 = Part("test", "ADS7042", footprint="test:ADS7042")
u1[1] += vdd        # DVDD
u1[2] += sclk       # SCLK
u1[3] += miso       # SDO -> MISO
u1[4] += cs         # CS
u1[5] += gnd        # AINM (single-ended)
u1[6] += filt       # AINP
u1[7] += vdd        # AVDD
u1[8] += gnd        # GND

# Antialiasing RC filter: AIN -> R -> node -> C -> GND -> AINP
r_filt = R_0805(value="1k")
c_filt = C_0805(value="100nF")

ain   += r_filt[1]
r_filt[2] += filt
filt  += c_filt[1]
c_filt[2] += gnd

# Decoupling capacitors (100nF) at AVDD and DVDD pins
c_avdd = C_0805(value="100nF")
c_dvdd = C_0805(value="100nF")

u1[7] += c_avdd[1]
c_avdd[2] += gnd

u1[1] += c_dvdd[1]
c_dvdd[2] += gnd

# SPI chip select pull-up (10k to VDD)
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

ERC()
