from skidl import *

# Nets
vdd = Net("VDD")
gnd = Net("GND")
vbus_plus = Net("VBUS+")
vbus_minus = Net("VBUS-")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")

# Internal filtered nets
vin_plus = Net("VIN+")
vin_minus = Net("VIN-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# INA226
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd        # A1 to GND (address 0x40)
u1[2] += gnd        # A0 to GND
u1[3] += sda        # SDA
u1[4] += scl        # SCL
u1[5] += vdd        # VS
u1[6] += gnd        # GND
u1[7] += vin_minus  # VIN-
u1[8] += vin_plus   # VIN+

# Shunt resistor between VBUS+ and VBUS-
r_shunt = R_0805(value="1k")
vbus_plus += r_shunt[1]
r_shunt[2] += vbus_minus

# Bus voltage filtering: RC low-pass on VIN+ and VIN-
r_filt_plus = R_0805(value="10k")
c_filt_plus = C_0805(value="100nF")
vbus_plus += r_filt_plus[1]
r_filt_plus[2] += vin_plus
vin_plus += c_filt_plus[1]
c_filt_plus[2] += gnd

r_filt_minus = R_0805(value="10k")
c_filt_minus = C_0805(value="100nF")
vbus_minus += r_filt_minus[1]
r_filt_minus[2] += vin_minus
vin_minus += c_filt_minus[1]
c_filt_minus[2] += gnd

# I2C pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1]
r_sda[2] += sda
vdd += r_scl[1]
r_scl[2] += scl

# Decoupling capacitor for INA226
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ALERT output net (no pin available on provided 8-pin symbol)
# alert net declared but unconnected

ERC()
