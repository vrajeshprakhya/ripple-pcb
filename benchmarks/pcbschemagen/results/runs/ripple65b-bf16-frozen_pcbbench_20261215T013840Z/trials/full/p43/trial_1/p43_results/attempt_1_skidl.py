from skidl import *

# ---- Nets ----
vdd = Net("VDD")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")
wp  = Net("WP")

# ---- EEPROM: AT24C256 (SOIC-8) ----
u1 = Part("test", "AT24C256", footprint="test:AT24C256")

# Address configuration: A0=A1=A2=GND -> base address 0x50
u1[1] += gnd   # A0
u1[2] += gnd   # A1
u1[3] += gnd   # A2
u1[4] += gnd   # GND
u1[5] += sda   # SDA (open-drain, bidirectional)
u1[6] += scl   # SCL (open-drain input)
u1[7] += wp    # WP  (write protect: high = protected, low = writable)
u1[8] += vdd   # VCC

# ---- Decoupling capacitor: 100nF between VDD and GND ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---- I2C pull-up resistors: 4.7k on SDA and SCL ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")

vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
