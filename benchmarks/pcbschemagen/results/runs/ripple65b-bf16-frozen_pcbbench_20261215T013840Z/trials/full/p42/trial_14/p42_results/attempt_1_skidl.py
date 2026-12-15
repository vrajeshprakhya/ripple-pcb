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

# Flash memory
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Decoupling capacitor
c_dec = C_0805(value="100nF")

# CS pull-up
r_cs = R_0805(value="10k")

# WP# pull-up
r_wp = R_0805(value="10k")

# HOLD#/RESET# pull-up
r_hold = R_0805(value="10k")

# Power connections
u1[8] += vdd
u1[4] += gnd
c_dec[1] += vdd
c_dec[2] += gnd

# SPI connections
u1[1] += cs
u1[2] += miso
u1[5] += mosi
u1[6] += sclk

# Control pin pull-ups
u1[3] += r_wp[2]
u1[7] += r_hold[2]

# Pull-up resistors to VDD
r_cs[1] += vdd
r_cs[2] += cs
r_wp[1] += vdd
r_hold[1] += vdd

ERC()
