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

# Pull-up resistors and decoupling capacitor
r_cs   = R_0805(value="10k")
r_wp   = R_0805(value="10k")
r_hold = R_0805(value="10k")
c_dec  = C_0805(value="100nF")

# Flash memory
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")
u1[1] += cs          # CS
u1[2] += miso        # DO / MISO
u1[3] += r_wp[2]     # WP# (pulled up)
u1[4] += gnd         # GND
u1[5] += mosi        # DI / MOSI
u1[6] += sclk        # CLK
u1[7] += r_hold[2]   # HOLD# / RESET# (pulled up)
u1[8] += vdd         # VCC

# CS pull-up
vdd += r_cs[1]
cs  += r_cs[2]

# WP# pull-up
vdd += r_wp[1]

# HOLD# pull-up
vdd += r_hold[1]

# Decoupling capacitor
c_dec[1] += vdd
c_dec[2] += gnd

ERC()
