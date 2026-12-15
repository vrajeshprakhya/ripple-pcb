from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
miso = Net("MISO")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Power and Ground
u1[8] += vdd
u1[4] += gnd

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# SPI Interface Connections
u1[1] += cs    # CS
u1[2] += miso  # DO (MISO)
u1[5] += mosi  # DI (MOSI)
u1[6] += sclk  # CLK

# CS Pull-up (as per design rule)
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# WP# (Pin 3) and HOLD# (Pin 7) handling
# These are active low; pull them high to enable normal operation
r_wp = R_0805(value="10k")
vdd += r_wp[1]
u1[3] += r_wp[2]

r_hold = R_0805(value="10k")
vdd += r_hold[1]
u1[7] += r_hold[2]

ERC()
