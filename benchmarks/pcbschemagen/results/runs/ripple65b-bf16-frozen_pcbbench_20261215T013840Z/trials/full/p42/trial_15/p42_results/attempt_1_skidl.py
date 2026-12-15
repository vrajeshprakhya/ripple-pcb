from skidl import *

# Nets
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
miso  = Net("MISO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Flash memory
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# CS pull-up (10k)
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]
u1[1] += cs

# WP# pull-up (10k)
r_wp = R_0805(value="10k")
vdd += r_wp[1]
u1[3] += r_wp[2]

# HOLD#/RESET# pull-up (10k)
r_hold = R_0805(value="10k")
vdd += r_hold[1]
u1[7] += r_hold[2]

# SPI signals
u1[2] += miso   # DO / IO1 -> MISO output
u1[5] += mosi   # DI / IO0 <- MOSI input
u1[6] += sclk   # CLK

# Power and ground
u1[8] += vdd    # VCC
u1[4] += gnd    # GND

# Decoupling capacitor (100nF)
c_dec = C_0805(value="100nF")
vdd += c_dec[1]
gnd += c_dec[2]

ERC()
