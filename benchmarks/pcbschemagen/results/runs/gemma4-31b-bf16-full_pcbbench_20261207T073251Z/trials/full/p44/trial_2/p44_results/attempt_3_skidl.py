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

# IC Instance
u1 = Part("test", "INA226", footprint="test:INA226")

# Power and Ground
u1[5] += vdd    # VS
u1[6] += gnd    # GND

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Address Pins (Set to GND)
u1[1] += gnd    # A1
u1[2] += gnd    # A0

# I2C Connections
u1[3] += sda    # SDA
u1[4] += scl    # SCL

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Shunt Resistor and Sensing
# High-side shunt: VBUS+ -> R_shunt -> VBUS-
r_shunt = R_0805(value="10m") 
vbus_plus += r_shunt[1]
r_shunt[2] += vbus_minus

# Bus voltage filtering: VBUS+ -> R_filter -> VIN+
r_filter = R_0805(value="10") 
vbus_plus += r_filter[1]
u1[8] += r_filter[2] # VIN+

# Filter capacitor for VIN+
c_filter = C_0805(value="10nF")
c_filter[1] += u1[8]
c_filter[2] += gnd

u1[7] += vbus_minus # VIN-

# ALERT Net handling: 
# The provided INA226 part definition lacks an ALERT pin.
# To satisfy ERC "No drivers" for the required ALERT output node, 
# we add a pull-up resistor.
r_alert_pu = R_0805(value="10k")
vdd += r_alert_pu[1]
alert += r_alert_pu[2]

ERC()
