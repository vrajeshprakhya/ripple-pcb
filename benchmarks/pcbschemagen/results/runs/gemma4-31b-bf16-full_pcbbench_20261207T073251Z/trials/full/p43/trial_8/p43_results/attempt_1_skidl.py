from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")
wp  = Net("WP")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "AT24C256", footprint="test:AT24C256")

# Power and Ground
u1[8] += vdd
u1[4] += gnd

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# I2C Bus Connections
u1[5] += sda
u1[6] += scl

# I2C Pull-up resistors
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Address Configuration (Tie A0, A1, A2 to GND for address 0x50)
u1[1] += gnd
u1[2] += gnd
u1[3] += gnd

# Write Protect
u1[7] += wp

ERC()
