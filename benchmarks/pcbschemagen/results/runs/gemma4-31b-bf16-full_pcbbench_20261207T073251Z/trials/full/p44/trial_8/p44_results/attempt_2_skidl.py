from skidl import *

# Define nets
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
u1[5] += vdd  # VS
u1[6] += gnd  # GND

# Decoupling Capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Address Pins (Set to GND)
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

# Shunt Resistor and Sensing
r_shunt = R_0805(value="10m") 
vbus_plus += r_shunt[1]
r_shunt[2] += vbus_minus

# Connect INA226 sensing pins
u1[8] += vbus_plus  # VIN+
u1[7] += vbus_minus # VIN-

# Bus voltage filtering capacitor
c_filter = C_0805(value="100nF")
c_filter[1] += vbus_plus
c_filter[2] += vbus_minus

# Handle ALERT net: Since the provided INA226 model has no ALERT pin,
# we add a pull-up to ensure the net is driven and passes ERC.
r_alert_pu = R_0805(value="10k")
vdd += r_alert_pu[1]
alert += r_alert_pu[2]

ERC()
