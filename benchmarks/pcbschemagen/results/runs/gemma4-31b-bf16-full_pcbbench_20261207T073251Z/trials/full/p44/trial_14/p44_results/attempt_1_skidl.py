from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
vbus_plus = Net("VBUS+")
vbus_minus = Net("VBUS-")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "INA226", footprint="test:INA226")

# Power and Ground
u1[5] += vdd  # VS
u1[6] += gnd  # GND

# Decoupling capacitor for VDD
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Address pins to GND
u1[1] += gnd  # A1
u1[2] += gnd  # A0

# I2C Connections
u1[3] += sda  # SDA
u1[4] += scl  # SCL

# I2C Pull-up Resistors
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Shunt Resistor and Bus Voltage Filtering
# VBUS+ -> R_filter -> u1[8] (VIN+)
# VBUS- -> u1[7] (VIN-)
r_shunt = R_0805(value="10m") # Example shunt value
vbus_plus += r_shunt[1]
vbus_minus += r_shunt[2]

# Bus voltage filtering on VIN+
r_filt = R_0805(value="10")
c_filt = C_0805(value="100nF")

vbus_minus += u1[7] # VIN-
r_shunt[2] += u1[7] # Shunt is between VBUS+ and VBUS-

# Connect VIN+ with filtering
# Note: The shunt is the primary path, the filter is for the sense pin
vbus_plus += r_filt[1]
r_filt[2] += u1[8]
u1[8] += c_filt[1]
c_filt[2] += gnd

# The provided INA226 pin list does not include the ALERT pin.
# Therefore, the ALERT net remains unconnected to the IC.

ERC()
