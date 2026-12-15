from skidl import *

# Define nets
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
miso  = Net("MISO")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Power and Ground
u1[8] += vdd
u1[4] += gnd

# Decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# SPI Interface connections
u1[1] += cs    # CS
u1[6] += sclk  # CLK
u1[5] += mosi  # DI
u1[2] += miso  # DO

# CS Pull-up (Required by rule)
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# WP# (Write Protect) Pull-up to disable write protection
r_wp = R_0805(value="10k")
r_wp[1] += vdd
r_wp[2] += u1[3]

# HOLD#/RESET# Pull-up to prevent hold/reset state
r_hold = R_0805(value="10k")
r_hold[1] += vdd
r_hold[2] += u1[7]

ERC()
