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

# Power and Ground connections
u1[8] += vdd  # VCC
u1[4] += gnd  # GND

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# I2C Bus connections
u1[5] += sda  # SDA
u1[6] += scl  # SCL

# I2C Pull-up resistors
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Address configuration (Tie A0, A1, A2 to GND for address 0x50)
u1[1] += gnd  # A0
u1[2] += gnd  # A1
u1[3] += gnd  # A2

# Write Protect connection
u1[7] += wp  # WP

ERC()
