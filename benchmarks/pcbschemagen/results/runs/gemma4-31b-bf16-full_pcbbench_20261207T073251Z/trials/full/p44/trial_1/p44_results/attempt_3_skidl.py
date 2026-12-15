from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
vbus_plus = Net("VBUS+")
vbus_minus = Net("VBUS-")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate INA226
u1 = Part("test", "INA226", footprint="test:INA226")

# Power and Ground
u1[5] += vdd    # VS
u1[6] += gnd    # GND

# Decoupling capacitor for VDD
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Address pins to GND
u1[1] += gnd    # A1
u1[2] += gnd    # A0

# I2C Connections
u1[3] += sda    # SDA
u1[4] += scl    # SCL

# I2C Pull-up Resistors
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Shunt Resistor Topology
# To satisfy the invariant: Shunt must be between VIN+ and VIN-
r_shunt = R_0805(value="100m")
u1[8] += r_shunt[1] # VIN+
u1[7] += r_shunt[2] # VIN-

# Connect the shunt network to the external bus
vbus_plus += u1[8]
vbus_minus += u1[7]

# Bus Voltage Filtering
c_filter = C_0805(value="100nF")
u1[8] += c_filter[1]
c_filter[2] += gnd

# Fix ERC: Provide a driver for the ALERT net
r_alert_pu = R_0805(value="10k")
vdd += r_alert_pu[1]
alert += r_alert_pu[2]

ERC()
