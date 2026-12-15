from skidl import *

# Define nets (input/output nodes)
VDD = Net("VDD")
GND = Net("GND")
SDA = Net("SDA")
SCL = Net("SCL")
WP  = Net("WP")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# AT24C256 EEPROM
u1 = Part("test", "AT24C256", footprint="test:AT24C256")
u1[8] += VDD   # VCC
u1[4] += GND   # GND
u1[5] += SDA   # SDA
u1[6] += SCL   # SCL
u1[7] += WP    # Write Protect

# Address configuration: A0, A1, A2 tied to GND for base address 0x50
u1[1] += GND   # A0 = 0
u1[2] += GND   # A1 = 0
u1[3] += GND   # A2 = 0

# Decoupling capacitor (100 nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += VDD
c1[2] += GND

# I2C pull-up resistors (4.7k on SDA and SCL)
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
r_sda[1] += VDD
r_sda[2] += SDA
r_scl[1] += VDD
r_scl[2] += SCL

ERC()
