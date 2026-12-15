from skidl import *

# ==============================
# Nets
# ==============================
vdd        = Net("VDD")
gnd        = Net("GND")
vbus_plus  = Net("VBUS+")
vbus_minus = Net("VBUS-")
sda        = Net("SDA")
scl        = Net("SCL")
alert      = Net("ALERT")          # Output node (ALERT pin not exposed on 8-pin symbol)

# ==============================
# High-side shunt resistor
# ==============================
r_shunt = Part("test", "R", value="0.1", footprint="test:R_0805")
r_shunt[1] += vbus_plus            # Supply side of shunt
r_shunt[2] += vbus_minus           # Load side of shunt

# ==============================
# Bus voltage RC filter on VIN+
# ==============================
r_filter = Part("test", "R", value="1k", footprint="test:R_0805")
c_filter = Part("test", "C", value="100nF", footprint="test:C_0805")
vin_filt = Net("VIN+_FILT")

vbus_plus += r_filter[1]
r_filter[2] += vin_filt
vin_filt += c_filter[1]
c_filter[2] += gnd

# ==============================
# INA226 power monitor
# ==============================
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd            # A1 -> GND (address)
u1[2] += gnd            # A0 -> GND (address)
u1[3] += sda            # SDA
u1[4] += scl            # SCL
u1[5] += vdd            # VS (3.3V supply)
u1[6] += gnd            # GND
u1[7] += vbus_minus     # VIN- (load side of shunt)
u1[8] += vin_filt       # VIN+ (supply side of shunt, filtered)

# ==============================
# Decoupling capacitor (100nF between VS and GND)
# ==============================
c_dec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_dec[1] += vdd
c_dec[2] += gnd

# ==============================
# I2C pull-up resistors (4.7k on SDA and SCL)
# ==============================
r_sda = Part("test", "R", value="4.7k", footprint="test:R_0805")
r_scl = Part("test", "R", value="4.7k", footprint="test:R_0805")

vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
