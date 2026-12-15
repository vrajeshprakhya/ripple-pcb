from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
miso = Net("MISO")
cs = Net("CS")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Flash IC
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Power and Ground connections
u1[8] += vdd  # VCC
u1[4] += gnd  # GND

# SPI Signal connections
u1[1] += cs    # CS
u1[2] += miso  # DO (MISO)
u1[5] += mosi  # DI (MOSI)
u1[6] += sclk  # CLK

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# CS Pull-up (Required by design rule)
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# WP# (Write Protect) Pull-up to disable protection
r_wp = R_0805(value="10k")
r_wp[1] += vdd
r_wp[2] += u1[3]

# HOLD# (Hold/Reset) Pull-up to keep chip active
r_hold = R_0805(value="10k")
r_hold[1] += vdd
r_hold[2] += u1[7]

ERC()
