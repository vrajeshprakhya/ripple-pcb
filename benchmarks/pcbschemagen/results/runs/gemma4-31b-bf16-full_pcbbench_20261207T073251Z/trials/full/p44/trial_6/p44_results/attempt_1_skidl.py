from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
vbus_plus = Net("VBUS+")
vbus_minus = Net("VBUS-")
sda = Net("SDA")
scl = Net("SCL")
alert = Net("ALERT") # Defined as requested, though part pins are limited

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

# I2C Address Pins (Set to 0x40 by grounding A0 and A1)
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
# Shunt resistor (R_shunt) placed between VBUS+ and VBUS-
r_shunt = R_0805(value="10m") # Example 10mOhm shunt
vbus_plus += r_shunt[1]
r_shunt[2] += vbus_minus

# Connect INA226 sensing pins
u1[8] += vbus_plus  # VIN+
u1[7] += vbus_minus # VIN-

# Note: ALERT pin is not present in the provided INA226 pin list [1-8]
# Therefore, the 'alert' net remains unconnected to the IC.

ERC()
