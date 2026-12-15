from skidl import *

# ===================== Nets =====================
vdd       = Net("VDD")
gnd       = Net("GND")
vbus_p    = Net("VBUS+")
vbus_m    = Net("VBUS-")
sda       = Net("SDA")
scl       = Net("SCL")
alert     = Net("ALERT")
shunt_top = Net("SHUNT_TOP")   # filtered bus voltage -> top of shunt (VIN+)
shunt_bot = Net("SHUNT_BOT")   # bottom of shunt (VIN-)

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== INA226 =====================
u1 = Part("test", "INA226", footprint="test:INA226")
u1[5] += vdd        # VS   - 3.3V supply
u1[6] += gnd        # GND
u1[8] += shunt_top  # VIN+ - supply side of shunt (filtered)
u1[7] += shunt_bot  # VIN- - load side of shunt
u1[3] += sda        # SDA  - I2C data
u1[4] += scl        # SCL  - I2C clock
u1[1] += gnd        # A1   - address pin -> GND (addr 0x40)
u1[2] += gnd        # A0   - address pin -> GND

# ===================== Decoupling =====================
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ===================== High-side shunt (directly across sense pins) =====================
r_shunt = R_0805(value="1m")
shunt_top += r_shunt[1]
r_shunt[2] += shunt_bot

# ===================== Bus voltage RC filter =====================
r_f = R_0805(value="100")
c_f = C_0805(value="100nF")
vbus_p += r_f[1]
r_f[2] += shunt_top
c_f[1] += shunt_top
c_f[2] += gnd

# ===================== Load side of shunt =====================
shunt_bot += vbus_m

# ===================== I2C pull-ups =====================
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# ===================== ALERT output pull-up =====================
r_alert = R_0805(value="10k")
vdd += r_alert[1]
alert += r_alert[2]

ERC()
