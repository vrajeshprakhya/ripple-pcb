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
u1[5] += vdd    # VS
u1[6] += gnd    # GND

# Decoupling capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# I2C Address pins to GND
u1[1] += gnd    # A1
u1[2] += gnd    # A0

# I2C Bus connections
u1[3] += sda    # SDA
u1[4] += scl    # SCL

# I2C Pull-up resistors
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Shunt Resistor and Sensing
# VBUS+ -> Shunt -> VBUS-
# Using a low value resistor for the shunt (e.g., 10mOhm)
r_shunt = R_0805(value="10m")
vbus_plus += r_shunt[1]
r_shunt[2] += vbus_minus

# Bus Voltage Filtering on VIN+
# VBUS+ -> R_filter -> VIN+
r_filter = R_0805(value="1k")
vbus_plus += r_filter[1]
u1[8] += r_filter[2] # VIN+

# Filter capacitor to GND
c_filter = C_0805(value="100nF")
c_filter[1] += u1[8]
c_filter[2] += gnd

# Sense Minus connection
u1[7] += vbus_minus # VIN-

# Note: The provided INA226 component definition only has 8 pins.
# The ALERT pin is not present in the provided pin list [1-8].
# Therefore, the ALERT net remains unconnected to the IC.

ERC()
