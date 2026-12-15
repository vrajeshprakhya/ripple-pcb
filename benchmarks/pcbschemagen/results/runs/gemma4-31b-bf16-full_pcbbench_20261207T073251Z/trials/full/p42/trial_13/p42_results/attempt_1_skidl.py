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

# Instantiate IC
u1 = Part("test", "W25Q64JV", footprint="test:W25Q64JV")

# Power and Ground
u1[8] += vdd  # VCC
u1[4] += gnd  # GND

# Decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# SPI Interface
u1[1] += cs      # CS
u1[2] += miso    # DO (MISO)
u1[5] += mosi    # DI (MOSI)
u1[6] += sclk    # CLK

# CS Pull-up resistor
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# WP# and HOLD# handling (Tie high to disable)
# WP# (Pin 3) and HOLD# (Pin 7)
r_wp = R_0805(value="10k")
r_wp[1] += vdd
r_wp[2] += u1[3]

r_hold = R_0805(value="10k")
r_hold[1] += vdd
r_hold[2] += u1[7]

ERC()
