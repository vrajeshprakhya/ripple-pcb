from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd     = Net("VDD")
gnd     = Net("GND")
vbus_p  = Net("VBUS+")
vbus_n  = Net("VBUS-")
sda     = Net("SDA")
scl     = Net("SCL")
alert   = Net("ALERT")

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# INA226 monitor
# ------------------------------------------------------------------
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd        # A1 -> GND (address pin)
u1[2] += gnd        # A0 -> GND (address pin)
u1[3] += sda        # SDA
u1[4] += scl        # SCL
u1[5] += vdd        # VS (3.3V supply)
u1[6] += gnd        # GND
u1[7] += vbus_n     # VIN- (load side of shunt)
u1[8] += vbus_p     # VIN+ (supply side of shunt)
u1[9] += alert      # ALERT (open-drain alert output)

# ------------------------------------------------------------------
# High-side shunt resistor (0.1 ohm)
# ------------------------------------------------------------------
r_shunt = R_0805(value="0.1")
r_shunt[1] += vbus_p
r_shunt[2] += vbus_n

# ------------------------------------------------------------------
# Decoupling capacitor: VS to GND (100nF)
# ------------------------------------------------------------------
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ------------------------------------------------------------------
# Bus voltage filtering capacitors (100nF from sense pins to GND)
# ------------------------------------------------------------------
c_filt_p = C_0805(value="100nF")
c_filt_p[1] += vbus_p
c_filt_p[2] += gnd

c_filt_n = C_0805(value="100nF")
c_filt_n[1] += vbus_n
c_filt_n[2] += gnd

# ------------------------------------------------------------------
# I2C pull-up resistors (4.7k) on SDA and SCL
# ------------------------------------------------------------------
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
