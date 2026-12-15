from skidl import *

# --- Nets ---
vdd = Net("VDD")   # 3.3 V supply
gnd = Net("GND")   # Ground
sda = Net("SDA")   # I2C data (bidirectional, open-drain)
scl = Net("SCL")   # I2C clock
wp  = Net("WP")    # Write-protect control input

# --- EEPROM (AT24C256, SOIC-8) ---
u1 = Part("test", "AT24C256", footprint="test:AT24C256")
u1[1] += gnd       # A0 = 0  -> base address 0x50
u1[2] += gnd       # A1 = 0
u1[3] += gnd       # A2 = 0
u1[4] += gnd       # GND
u1[5] += sda       # SDA (open-drain, bidirectional)
u1[6] += scl       # SCL
u1[7] += wp        # WP: low = writes enabled, high = protected
u1[8] += vdd       # VCC = 3.3 V

# --- I2C pull-up resistors (4.7k) ---
r_sda = Part("test", "R", value="4.7k", footprint="test:R_0805")
r_scl = Part("test", "R", value="4.7k", footprint="test:R_0805")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# --- Decoupling capacitor (100nF) ---
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

ERC()
