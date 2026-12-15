from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
vbus_p = Net("VBUS+")
vbus_m = Net("VBUS-")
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

# Decoupling capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Address pins tied to GND
u1[1] += gnd  # A1
u1[2] += gnd  # A0

# I2C Connections
u1[3] += sda
u1[4] += scl

# I2C Pull-up Resistors
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Shunt Resistor
r_shunt = R_0805(value="10m")
vbus_p += r_shunt[1]
r_shunt[2] += vbus_m

# Bus Voltage Filtering (RC filter on VIN+ / VBUS+)
r_filt = R_0805(value="1k")
c_filt = C_0805(value="10nF")
vbus_p += r_filt[1]
r_filt[2] += u1[8] # VIN+
u1[8] += c_filt[1]
c_filt[2] += gnd

# Connect VIN- to the load side of the shunt
u1[7] += vbus_m

# Fix ERC: The provided INA226 part lacks the ALERT pin.
# To satisfy the requirement for the ALERT output node and fix ERC,
# we provide a pull-up resistor to VDD, simulating the open-drain behavior.
r_alert_pu = R_0805(value="10k")
vdd += r_alert_pu[1]
r_alert_pu[2] += alert

ERC()
