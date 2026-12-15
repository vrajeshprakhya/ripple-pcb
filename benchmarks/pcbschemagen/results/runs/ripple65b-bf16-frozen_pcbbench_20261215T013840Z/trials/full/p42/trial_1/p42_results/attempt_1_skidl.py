from skidl import *

# Nets
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
miso  = Net("MISO")
cs    = Net("CS")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Flash IC
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Decoupling capacitor (100nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# CS pull-up (10k to VDD)
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs
u1[1] += cs

# WP# pull-up (10k to VDD)
r_wp = R_0805(value="10k")
r_wp[1] += vdd
r_wp[2] += u1[3]

# HOLD# pull-up (10k to VDD)
r_hold = R_0805(value="10k")
r_hold[1] += vdd
r_hold[2] += u1[7]

# Power connections
u1[8] += vdd
u1[4] += gnd

# SPI signal connections
u1[6] += sclk
u1[5] += mosi
u1[2] += miso

ERC()
