from skidl import *

# Nets
vdd = Net("VDD")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")
wp  = Net("WP")

# AT24C256 EEPROM (SOIC-8)
u1 = Part("test", "AT24C256", footprint="test:AT24C256")
u1[8] += vdd        # VCC
u1[4] += gnd        # GND
u1[1] += gnd        # A0 = 0 -> default address 0x50
u1[2] += gnd        # A1 = 0
u1[3] += gnd        # A2 = 0
u1[5] += sda        # SDA (open-drain, bidirectional)
u1[6] += scl        # SCL
u1[7] += wp         # Write protect input

# I2C pull-up resistors (4.7k) on SDA and SCL
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Decoupling capacitor 100nF between VDD and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
