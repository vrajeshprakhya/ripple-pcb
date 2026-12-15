from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd = Net("VDD")     # 3.3 V supply
gnd = Net("GND")     # Ground
sda = Net("SDA")     # I2C serial data (bidirectional)
scl = Net("SCL")     # I2C serial clock (input to EEPROM)
wp  = Net("WP")      # Write-protect control input

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# AT24C256 EEPROM
# ------------------------------------------------------------------
u1 = Part("test", "AT24C256", footprint="test:AT24C256")

# Address configuration: A0=A1=A2=0 -> 7-bit base address 0x50
u1[1] += gnd         # A0 = 0
u1[2] += gnd         # A1 = 0
u1[3] += gnd         # A2 = 0

# Power
u1[4] += gnd         # GND
u1[8] += vdd         # VCC = 3.3 V

# I2C interface
u1[5] += sda         # SDA (open-drain, bidirectional)
u1[6] += scl         # SCL

# Write protect
u1[7] += wp          # WP: high = protected, low = writes enabled

# ------------------------------------------------------------------
# I2C pull-up resistors (4.7 kOhm) on SDA and SCL
# ------------------------------------------------------------------
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")

vdd += r_sda[1]
sda += r_sda[2]

vdd += r_scl[1]
scl += r_scl[2]

# ------------------------------------------------------------------
# Decoupling capacitor: 100 nF between VDD and GND
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
