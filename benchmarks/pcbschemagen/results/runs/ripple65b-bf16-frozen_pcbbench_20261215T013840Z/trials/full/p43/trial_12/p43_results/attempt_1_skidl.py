from skidl import *

# Nets
vdd = Net("VDD")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")
wp  = Net("WP")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# EEPROM
u1 = Part("test", "AT24C256", footprint="test:AT24C256")

# Power connections
u1[8] += vdd   # VCC
u1[4] += gnd   # GND

# Address configuration: A0, A1, A2 tied to GND -> 7-bit address 0x50
u1[1] += gnd   # A0
u1[2] += gnd   # A1
u1[3] += gnd   # A2

# I2C data and clock
u1[5] += sda   # SDA
u1[6] += scl   # SCL

# Write protect input
u1[7] += wp    # WP

# I2C pull-up resistors (4.7k to VDD)
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Decoupling capacitor (100nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
