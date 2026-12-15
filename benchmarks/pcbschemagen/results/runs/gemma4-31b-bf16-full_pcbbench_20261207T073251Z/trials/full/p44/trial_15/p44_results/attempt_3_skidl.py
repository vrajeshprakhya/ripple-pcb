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

# IC instantiation
u1 = Part("test", "INA226", footprint="test:INA226")

# Power and Decoupling
u1[5] += vdd
u1[6] += gnd
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# I2C Address pins to GND
u1[1] += gnd
u1[2] += gnd

# I2C Bus connections
u1[3] += sda
u1[4] += scl

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Shunt Resistor Topology
# The shunt must be between VIN+ (pin 8) and VIN- (pin 7)
r_shunt = R_0805(value="10m")
u1[8] += r_shunt[1]
u1[7] += r_shunt[2]

# Connect external bus nets to the IC pins
vbus_plus += u1[8]
vbus_minus += u1[7]

# Bus Voltage Filtering
# Filter capacitor on VIN+ to GND to stabilize bus voltage measurement
c_filt = C_0805(value="100nF")
c_filt[1] += u1[8]
c_filt[2] += gnd

# Fix ERC for ALERT: The provided INA226 part lacks the Alert pin.
# We provide a pull-up to the ALERT net so it is driven.
r_alert_pu = R_0805(value="100k")
r_alert_pu[1] += vdd
r_alert_pu[2] += alert

ERC()
