from skidl import *

# Nets
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
miso  = Net("MISO")

# Flash IC
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Power connections
u1[8] += vdd
u1[4] += gnd

# SPI connections
u1[1] += cs      # CS (active low)
u1[2] += miso    # DO / MISO output
u1[5] += mosi    # DI / MOSI input
u1[6] += sclk    # CLK / SCLK input

# CS pull-up (10k to VDD)
r_cs = Part("test", "R", value="10k", footprint="test:R_0805")
vdd += r_cs[1]
cs  += r_cs[2]

# WP# pull-up (10k to VDD) - keeps write protect inactive
r_wp = Part("test", "R", value="10k", footprint="test:R_0805")
vdd += r_wp[1]
u1[3] += r_wp[2]

# HOLD#/RESET# pull-up (10k to VDD) - keeps hold inactive
r_hold = Part("test", "R", value="10k", footprint="test:R_0805")
vdd += r_hold[1]
u1[7] += r_hold[2]

# Decoupling capacitor 100nF between VDD and GND
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
vdd += c1[1]
gnd += c1[2]

ERC()
