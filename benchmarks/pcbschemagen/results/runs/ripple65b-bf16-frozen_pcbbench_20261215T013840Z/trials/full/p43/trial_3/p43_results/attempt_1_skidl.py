from skidl import *

# --- Nets ---
vdd = Net("VDD")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")
wp  = Net("WP")

# --- Templates ---
AT24C256 = Part("test", "AT24C256", TEMPLATE, footprint="test:AT24C256")
R_0805   = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805   = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- EEPROM instance ---
u1 = AT24C256()

# Power
u1[8] += vdd          # VCC
u1[4] += gnd          # GND

# I2C bus
u1[5] += sda          # SDA
u1[6] += scl          # SCL

# Write protect (external control)
u1[7] += wp           # WP

# Address configuration: all GND -> 7-bit base address 0x50
u1[1] += gnd          # A0 = 0
u1[2] += gnd          # A1 = 0
u1[3] += gnd          # A2 = 0

# --- I2C pull-up resistors (4.7k) ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# --- Decoupling capacitor (100nF) ---
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
