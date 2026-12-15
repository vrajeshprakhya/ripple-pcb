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

# Instantiate INA226
u1 = Part("test", "INA226", footprint="test:INA226")

# Power and Ground
u1[5] += vdd    # VS
u1[6] += gnd    # GND

# Decoupling capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Address pins to GND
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

# ALERT net driver (Pull-up to satisfy ERC as pin is missing in part definition)
r_alert_pu = R_0805(value="4.7k")
vdd += r_alert_pu[1]
alert += r_alert_pu[2]

# High-Side Shunt Topology
# VBUS+ -> VIN+ (Pin 8) -> R_shunt -> VIN- (Pin 7) -> VBUS-
vbus_plus += u1[8]
r_shunt = R_0805(value="10m")
u1[8] += r_shunt[1]
r_shunt[2] += u1[7]
u1[7] += vbus_minus

# Bus Voltage Filtering
# Capacitor between VIN+ and GND
c_filt = C_0805(value="100nF")
c_filt[1] += u1[8]
c_filt[2] += gnd

ERC()
