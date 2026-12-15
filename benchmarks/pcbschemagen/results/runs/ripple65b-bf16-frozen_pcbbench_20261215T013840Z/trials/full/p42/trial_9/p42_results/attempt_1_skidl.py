from skidl import *

# Define nets
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
miso  = Net("MISO")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate passives
r_cs   = R_0805(value="10k")   # CS pull-up
r_wp   = R_0805(value="10k")   # WP# pull-up
r_hold = R_0805(value="10k")   # HOLD# pull-up
c1     = C_0805(value="100nF") # VDD decoupling

# Instantiate W25Q64JV flash
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Power connections
u1[8] += vdd          # VCC
u1[4] += gnd          # GND

# SPI signal connections
u1[6] += sclk         # CLK
u1[5] += mosi         # DI / IO0
u1[2] += miso         # DO / IO1
u1[1] += cs           # CS (active low)

# WP# and HOLD# pull-ups to VDD
r_wp[1]   += vdd
r_wp[2]   += u1[3]    # WP# / IO2

r_hold[1] += vdd
r_hold[2] += u1[7]    # HOLD# / IO3

# CS pull-up
r_cs[1] += vdd
r_cs[2] += cs

# Decoupling capacitor
c1[1] += vdd
c1[2] += gnd

ERC()
