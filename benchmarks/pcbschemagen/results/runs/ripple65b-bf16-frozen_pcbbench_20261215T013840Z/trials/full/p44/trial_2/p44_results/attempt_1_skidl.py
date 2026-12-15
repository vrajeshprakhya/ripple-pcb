from skidl import *

# ---------- Nets ----------
vdd    = Net("VDD")
gnd    = Net("GND")
vbus_p = Net("VBUS+")
vbus_n = Net("VBUS-")
sda    = Net("SDA")
scl    = Net("SCL")
alert  = Net("ALERT")

# ---------- INA226 current/voltage/power monitor ----------
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd        # A1 -> GND (address select)
u1[2] += gnd        # A0 -> GND (address select)
u1[3] += sda        # SDA
u1[4] += scl        # SCL
u1[5] += vdd        # VS (supply)
u1[6] += gnd        # GND
u1[7] += vbus_n     # VIN- (load side of shunt)
u1[8] += vbus_p     # VIN+ (supply side of shunt)

# ---------- Decoupling capacitor on INA226 supply ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---------- I2C pull-up resistors ----------
r_sda = Part("test", "R", value="4.7k", footprint="test:R_0805")
r_scl = Part("test", "R", value="4.7k", footprint="test:R_0805")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# ---------- High-side shunt resistor ----------
r_shunt = Part("test", "R", value="0.1", footprint="test:R_0805")
vbus_p += r_shunt[1]
r_shunt[2] += vbus_n

# ---------- Bus voltage filter capacitor ----------
c_filt = C_0805(value="100nF")
c_filt[1] += vbus_p
c_filt[2] += gnd

ERC()
