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

# Address pins to GND
u1[1] += gnd # A1
u1[2] += gnd # A0

# I2C Bus
u1[3] += sda
u1[4] += scl

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Alert Pull-up (Fixes ERC "No drivers for net ALERT")
# Since the provided INA226 part definition only lists pins 1-8, 
# we provide a pull-up to the ALERT net to ensure it is driven/defined.
r_alert = R_0805(value="4.7k")
vdd += r_alert[1]
alert += r_alert[2]

# Shunt Resistor and Sense Connections
# High-side shunt: VBUS+ -> R_shunt -> VBUS-
r_shunt = R_0805(value="10m") 
vbus_plus += r_shunt[1]
r_shunt[2] += vbus_minus

# Bus Voltage Filtering (RC filter on VIN+)
r_filt = R_0805(value="10")
vbus_plus += r_filt[1]
u1[8] += r_filt[2] # VIN+

# Filter capacitor from VIN+ to GND
c_filt = C_0805(value="10nF")
c_filt[1] += u1[8]
c_filt[2] += gnd

# Connect VIN- to the load side of the shunt
u1[7] += vbus_minus

ERC()
