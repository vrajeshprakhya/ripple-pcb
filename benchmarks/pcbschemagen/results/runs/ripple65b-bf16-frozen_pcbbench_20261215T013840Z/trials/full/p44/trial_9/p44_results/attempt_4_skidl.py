from skidl import *

# ----------------------------------------------------------------------
# Nets (signals, power rails, ground)
# ----------------------------------------------------------------------
vdd       = Net("VDD")        # 3.3 V supply rail
gnd       = Net("GND")        # Ground
vbus_p    = Net("VBUS+")      # Bus positive (high-side input)
vbus_n    = Net("VBUS-")      # Bus negative (load side of shunt)
sda       = Net("SDA")        # I2C data
scl       = Net("SCL")        # I2C clock

# ----------------------------------------------------------------------
# INA226 - 36V, 16-bit I2C power monitor
# Note: this symbol variant exposes 8 pins and has no ALERT pin,
#       so no ALERT net is declared.
# ----------------------------------------------------------------------
ina = Part("test", "INA226", footprint="test:INA226")
ina[1] += gnd                 # A1 -> GND (address bit 1)
ina[2] += gnd                 # A0 -> GND (address bit 0)  => addr 0x40
ina[3] += sda                 # SDA
ina[4] += scl                 # SCL
ina[5] += vdd                 # VS (2.7V - 5.5V supply)
ina[6] += gnd                 # GND
ina[7] += vbus_n              # VIN- (load side of shunt)
# ina[8] (VIN+) is connected below via the filter network

# ----------------------------------------------------------------------
# 100nF decoupling on INA226 VS <-> GND  (required for every IC)
# ----------------------------------------------------------------------
c_dec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_dec[1] += vdd
c_dec[2] += gnd

# ----------------------------------------------------------------------
# I2C pull-up resistors (4.7k on SDA and SCL)
# ----------------------------------------------------------------------
r_sda = Part("test", "R", value="4.7k", footprint="test:R_0805")
r_scl = Part("test", "R", value="4.7k", footprint="test:R_0805")

vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# ----------------------------------------------------------------------
# High-side shunt resistor (1 ohm) directly between VIN+ and VIN-
# ----------------------------------------------------------------------
r_shunt = Part("test", "R", value="1", footprint="test:R_0805")
ina[8] += r_shunt[1]          # VIN+ -> shunt
r_shunt[2] += ina[7]          # shunt -> VIN-

# ----------------------------------------------------------------------
# Bus voltage RC filter (10k series + 100nF to GND) on the VIN+ tap
# VBUS+ -> R_filt -> VIN+ ; C_filt from VIN+ to GND
# f_c = 1 / (2*pi*10k*100nF) ~= 160 Hz
# ----------------------------------------------------------------------
r_filt = Part("test", "R", value="10k", footprint="test:R_0805")
c_filt = Part("test", "C", value="100nF", footprint="test:C_0805")

vbus_p += r_filt[1]
r_filt[2] += ina[8]           # filter output -> VIN+
ina[8] += c_filt[1]           # filter cap from VIN+ ...
c_filt[2] += gnd              # ... to GND

# ----------------------------------------------------------------------
# Electrical Rule Check
# ----------------------------------------------------------------------
ERC()
