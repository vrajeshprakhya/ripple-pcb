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

# Shunt Resistor Topology
# The shunt resistor must be between VIN+ (Pin 8) and VIN- (Pin 7)
r_shunt = R_0805(value="10m")
u1[8] += r_shunt[1] # VIN+
u1[7] += r_shunt[2] # VIN-

# Connect external bus nodes to the sense pins
vbus_plus += u1[8]
vbus_minus += u1[7]

# Bus voltage filtering (Capacitor on VIN+)
c_filter = C_0805(value="100nF")
c_filter[1] += u1[8]
c_filter[2] += gnd

# Fix ERC for ALERT net
r_alert_pullup = R_0805(value="4.7k")
vdd += r_alert_pullup[1]
alert += r_alert_pullup[2]

ERC()
