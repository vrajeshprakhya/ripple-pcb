from skidl import *

# Define nets
vdd   = Net("VDD")
gnd   = Net("GND")
a_in  = Net("AIN")
sclk  = Net("SCLK")
cs    = Net("CS")
miso  = Net("MISO")
a_filt = Net("A_FILT")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate ADS7042
u1 = Part("test", "ADS7042", footprint="test:ADS7042")

# Connect ADS7042 pins
u1[1] += vdd      # DVDD
u1[2] += sclk     # SCLK
u1[3] += miso     # SDO (MISO)
u1[4] += cs       # CS
u1[5] += gnd      # AINM (single-ended)
u1[6] += a_filt   # AINP
u1[7] += vdd      # AVDD
u1[8] += gnd      # GND

# RC antialiasing filter
r1 = R_0805(value="1k")
c1 = C_0805(value="100nF")
a_in   += r1[1]
r1[2]  += a_filt
c1[1]  += a_filt
c1[2]  += gnd

# Decoupling capacitor (VDD to GND)
c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

# SPI chip select pull-up
r2 = R_0805(value="10k")
vdd += r2[1]
cs  += r2[2]

ERC()
