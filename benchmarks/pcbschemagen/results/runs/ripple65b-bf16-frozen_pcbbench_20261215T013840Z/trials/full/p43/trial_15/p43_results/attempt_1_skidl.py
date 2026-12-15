from skidl import *

# Nets
vdd = Net("VDD")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")
wp  = Net("WP")

# AT24C256 EEPROM
u1 = Part("test", "AT24C256", footprint="test:AT24C256")
u1[8] += vdd      # VCC
u1[4] += gnd      # GND
u1[5] += sda      # SDA
u1[6] += scl      # SCL
u1[7] += wp       # Write protect input

# Address configuration: A0, A1, A2 tied to GND -> address 0x50
u1[1] += gnd      # A0
u1[2] += gnd      # A1
u1[3] += gnd      # A2

# Power supply decoupling
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

# I2C pull-up resistors
r_sda = Part("test", "R", value="4.7k", footprint="test:R_0805")
r_scl = Part("test", "R", value="4.7k", footprint="test:R_0805")

vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
