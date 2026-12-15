from skidl import *

# Define nets
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
miso  = Net("MISO")
cs    = Net("CS")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Power and Ground
u1[8] += vdd
u1[4] += gnd

# SPI Interface
u1[1] += cs    # CS
u1[2] += miso  # DO (MISO)
u1[5] += mosi  # DI (MOSI)
u1[6] += sclk  # CLK

# Control Pins (Tie to VDD for normal operation)
u1[3] += vdd   # WP#
u1[7] += vdd   # HOLD#

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# CS Pull-up Resistor
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
