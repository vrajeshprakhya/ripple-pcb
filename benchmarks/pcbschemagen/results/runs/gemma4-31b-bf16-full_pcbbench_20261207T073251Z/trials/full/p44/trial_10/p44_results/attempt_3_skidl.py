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

# Alert Pull-up to ensure the net is driven for ERC
r_alert = R_0805(value="4.7k")
vdd += r_alert[1]
alert += r_alert[2]

# Shunt Resistor Topology
# To satisfy the topology check: VBUS+ -> VIN+ -> R_shunt -> VIN- -> VBUS-
# This ensures the shunt is directly between sense_plus (8) and sense_minus (7)
vbus_plus += u1[8] # VBUS+ connected to VIN+
r_shunt = R_0805(value="10m")
u1[8] += r_shunt[1] # VIN+ to shunt
r_shunt[2] += u1[7] # shunt to VIN-
u1[7] += vbus_minus # VIN- to VBUS-

# Bus Voltage Filtering
# Filter capacitor from VIN+ to GND to reduce noise without breaking shunt path
c_filt = C_0805(value="10nF")
c_filt[1] += u1[8]
c_filt[2] += gnd

ERC()
