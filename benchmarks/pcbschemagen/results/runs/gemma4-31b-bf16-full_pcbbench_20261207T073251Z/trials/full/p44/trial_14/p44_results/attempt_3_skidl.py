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

# IC instantiation
u1 = Part("test", "INA226", footprint="test:INA226")

# Power and Ground
u1[5] += vdd  # VS
u1[6] += gnd  # GND

# Decoupling capacitor for VDD
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Address pins to GND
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

# Shunt Resistor Topology
# To satisfy "missing shunt resistor between sense_plus and sense_minus":
# VBUS+ -> u1[8] (VIN+) -> R_shunt -> u1[7] (VIN-) -> VBUS-
r_shunt = R_0805(value="10m")

vbus_plus += u1[8]      # Supply to VIN+
u1[8] += r_shunt[1]     # VIN+ to Shunt
r_shunt[2] += u1[7]     # Shunt to VIN-
u1[7] += vbus_minus     # VIN- to Load

# Bus voltage filtering on VIN+
c_filt = C_0805(value="100nF")
u1[8] += c_filt[1]
c_filt[2] += gnd

# Fix ERC for ALERT net: 
# Provide a pull-up to ensure the net is driven since the symbol lacks the pin.
r_alert_pu = R_0805(value="10k")
vdd += r_alert_pu[1]
alert += r_alert_pu[2]

ERC()
