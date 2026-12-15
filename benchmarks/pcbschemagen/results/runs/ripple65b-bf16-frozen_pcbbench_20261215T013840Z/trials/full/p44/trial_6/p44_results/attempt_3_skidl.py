from skidl import *

# ==================== Nets ====================
vdd    = Net("VDD")
gnd    = Net("GND")
vbus_p = Net("VBUS+")
vbus_n = Net("VBUS-")
sda    = Net("SDA")
scl    = Net("SCL")

# ==================== INA226 Power Monitor ====================
# NOTE: This library's INA226 symbol exposes 8 pins (A1, A0, SDA, SCL,
# VS, GND, VIN-, VIN+) and does NOT include an ALERT pin. The ALERT
# output is therefore not bondable in this symbol; ERC requires that
# no unconnected nets be declared.
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd        # A1 -> GND (I2C address 0x40)
u1[2] += gnd        # A0 -> GND
u1[3] += sda        # SDA (open-drain I/O)
u1[4] += scl        # SCL (open-drain input)
u1[5] += vdd        # VS (3.3V supply)
u1[6] += gnd        # GND
u1[7] += vbus_n     # VIN- (load side of shunt resistor)
u1[8] += vbus_p     # VIN+ (supply side of shunt resistor, via RC filter)

# ==================== High-Side Shunt Resistor ====================
r_shunt = Part("test", "R", value="1m", footprint="test:R_0805")
vbus_p += r_shunt[1]     # VBUS+ -> shunt
r_shunt[2] += vbus_n     # shunt -> VBUS-

# ==================== Bus Voltage RC Filter ====================
# Filters VBUS+ before it reaches the INA226 VIN+ pin.
r_filter = Part("test", "R", value="10k", footprint="test:R_0805")
c_filter = Part("test", "C", value="100nF", footprint="test:C_0805")
vbus_p      += r_filter[1]
r_filter[2] += u1[8]     # filtered bus voltage -> VIN+
r_filter[2] += c_filter[1]
c_filter[2] += gnd

# ==================== I2C Pull-ups ====================
r_sda = Part("test", "R", value="4.7k", footprint="test:R_0805")
r_scl = Part("test", "R", value="4.7k", footprint="test:R_0805")
vdd   += r_sda[1]
vdd   += r_scl[1]
sda   += r_sda[2]
scl   += r_scl[2]

# ==================== Decoupling ====================
c_vdd = Part("test", "C", value="100nF", footprint="test:C_0805")
c_vdd[1] += u1[5]   # VS
c_vdd[2] += u1[6]   # GND

ERC()
