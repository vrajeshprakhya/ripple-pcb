from skidl import *

# Nets
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
miso  = Net("MISO")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Flash IC
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Power connections
u1[8] += vdd
u1[4] += gnd

# Decoupling capacitor (100nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# CS pull-up (10k to VDD)
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]
u1[1] += cs

# WP# pull-up (10k to VDD)
r_wp = R_0805(value="10k")
vdd += r_wp[1]
u1[3] += r_wp[2]

# HOLD#/RESET# pull-up (10k to VDD)
r_hold = R_0805(value="10k")
vdd += r_hold[1]
u1[7] += r_hold[2]

# SPI signals
u1[6] += sclk
u1[5] += mosi
u1[2] += miso

ERC()
