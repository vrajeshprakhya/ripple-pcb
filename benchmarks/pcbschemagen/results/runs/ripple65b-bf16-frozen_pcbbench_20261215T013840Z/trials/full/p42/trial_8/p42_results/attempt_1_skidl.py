from skidl import *

# Nets
vdd  = Net("VDD")
gnd  = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs   = Net("CS")
miso = Net("MISO")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Flash memory
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# CS pull-up (10k)
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# WP# pull-up (10k)
r_wp = R_0805(value="10k")
vdd += r_wp[1]
u1[3] += r_wp[2]

# HOLD#/RESET# pull-up (10k)
r_hold = R_0805(value="10k")
vdd += r_hold[1]
u1[7] += r_hold[2]

# Flash pin connections
u1[1] += cs      # CS
u1[2] += miso    # DO / MISO
u1[4] += gnd     # GND
u1[5] += mosi    # DI / MOSI
u1[6] += sclk    # CLK
u1[8] += vdd     # VCC

ERC()
