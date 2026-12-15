from skidl import *

# ---------- Nets ----------
vdd    = Net("VDD")
gnd    = Net("GND")
vbus_p = Net("VBUS+")
vbus_n = Net("VBUS-")
sda    = Net("SDA")
scl    = Net("SCL")
alert  = Net("ALERT")
vin_f  = Net("VIN_F")   # filtered bus-voltage sense node

# ---------- IC: INA226 current/voltage/power monitor ----------
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd      # A1 -> GND (address select)
u1[2] += gnd      # A0 -> GND (address select)
u1[3] += sda      # SDA
u1[4] += scl      # SCL
u1[5] += vdd      # VS (2.7V-5.5V supply)
u1[6] += gnd      # GND
u1[7] += vbus_n   # VIN- (load side of shunt)
u1[8] += vin_f    # VIN+ (filtered supply side of shunt)

# ---------- Templates for passives ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Decoupling: 100nF between VS and GND ----------
c1 = C_0805(value="100nF")
c1[1] += u1[5]
c1[2] += u1[6]

# ---------- High-side shunt resistor ----------
r_shunt = R_0805(value="1k")
r_shunt[1] += vbus_p
r_shunt[2] += vbus_n

# ---------- Bus-voltage RC filter (VBUS+ -> R -> VIN_F -> C -> GND) ----------
r_filt = R_0805(value="10k")
c_filt = C_0805(value="100nF")
vbus_p += r_filt[1]
r_filt[2] += vin_f
c_filt[1] += vin_f
c_filt[2] += gnd

# ---------- I2C pull-ups (4.7k to VDD) ----------
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
