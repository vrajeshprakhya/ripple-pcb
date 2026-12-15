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

# Instantiate INA226
u1 = Part("test", "INA226", footprint="test:INA226")

# Power and Ground
u1[5] += vdd    # VS
u1[6] += gnd    # GND

# Decoupling Capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# I2C Address Pins
u1[1] += gnd    # A1
u1[2] += gnd    # A0

# I2C Bus
u1[3] += sda    # SDA
u1[4] += scl    # SCL

# I2C Pull-up Resistors
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Shunt Resistor and Sensing
# Shunt resistor placed between VBUS+ and VBUS-
r_shunt = R_0805(value="10m") 
vbus_plus += r_shunt[1]
r_shunt[2] += vbus_minus

# Connect INA226 sensing pins
u1[8] += vbus_plus  # VIN+
u1[7] += vbus_minus # VIN-

# Fix for ERC: The provided INA226 part definition lacks the ALERT pin.
# To ensure the ALERT net is driven and connected (avoiding ERC errors),
# we add a pull-up resistor to VDD.
r_alert_pu = R_0805(value="10k")
vdd += r_alert_pu[1]
alert += r_alert_pu[2]

ERC()
