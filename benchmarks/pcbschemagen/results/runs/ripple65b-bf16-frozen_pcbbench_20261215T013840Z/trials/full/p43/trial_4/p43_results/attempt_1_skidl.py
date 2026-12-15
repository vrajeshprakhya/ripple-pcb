from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vdd = Net("VDD")   # 3.3 V supply
gnd = Net("GND")   # Ground
sda = Net("SDA")   # I2C serial data (bidirectional, open-drain)
scl = Net("SCL")   # I2C serial clock
wp  = Net("WP")    # Write protect input (low = writes enabled)

# ---------------------------------------------------------------
# EEPROM: AT24C256 (SOIC-8)
# ---------------------------------------------------------------
u1 = Part("test", "AT24C256", footprint="test:AT24C256")

# Power
u1[8] += vdd       # VCC
u1[4] += gnd       # GND

# I2C interface
u1[5] += sda       # SDA (open-drain, bidirectional)
u1[6] += scl       # SCL

# Write protect input
u1[7] += wp        # WP (low = enable writes)

# Address configuration: A0, A1, A2 all tied to GND -> base address 0x50
u1[1] += gnd       # A0 = 0
u1[2] += gnd       # A1 = 0
u1[3] += gnd       # A2 = 0

# ---------------------------------------------------------------
# Decoupling capacitor: 100 nF between VCC and GND
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += u1[8]     # VCC
c1[2] += u1[4]     # GND

# ---------------------------------------------------------------
# I2C pull-up resistors: 4.7 kOhm on SDA and SCL
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")

vdd += r_sda[1], r_scl[1]   # top of pull-ups to VDD
sda += r_sda[2]             # bottom of pull-up to SDA
scl += r_scl[2]             # bottom of pull-up to SCL

ERC()
