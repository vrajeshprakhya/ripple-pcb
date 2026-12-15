from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd     = Net("VDD")        # 3.3 V supply
gnd     = Net("GND")        # Ground
vbus_p  = Net("VBUS+")      # Supply side of shunt (high-side bus +)
vbus_m  = Net("VBUS-")      # Load side of shunt (high-side bus -)
sda     = Net("SDA")        # I2C data
scl     = Net("SCL")        # I2C clock
alert   = Net("ALERT")      # Monitor alert output node

# Filtered analog sense nodes
vinp_f  = Net("VINP_F")     # Filtered VIN+ (supply side)
vinm_f  = Net("VINM_F")     # Filtered VIN- (load side)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# INA226 current / voltage / power monitor
# ------------------------------------------------------------------
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd        # A1 -> GND  (address select)
u1[2] += gnd        # A0 -> GND  (address select, => 0x40)
u1[3] += sda        # SDA
u1[4] += scl        # SCL
u1[5] += vdd        # VS  (3.3 V)
u1[6] += gnd        # GND
u1[7] += vinm_f     # VIN- (load side of shunt)
u1[8] += vinp_f     # VIN+ (supply side of shunt)

# ------------------------------------------------------------------
# Mandatory decoupling: 100 nF between VS and GND
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ------------------------------------------------------------------
# High-side shunt resistor between VBUS+ and VBUS-
# ------------------------------------------------------------------
r_shunt = R_0805(value="1k")
r_shunt[1] += vbus_p
r_shunt[2] += vbus_m

# ------------------------------------------------------------------
# Bus voltage filtering: RC low-pass on each sense line
# ------------------------------------------------------------------
r_f1 = R_0805(value="10k")
r_f2 = R_0805(value="10k")
c_f1 = C_0805(value="100nF")
c_f2 = C_0805(value="100nF")

# VIN+ path: VBUS+ -> R_f1 -> VINP_F -> C_f1 -> GND -> u1[8]
vbus_p += r_f1[1]
r_f1[2] += vinp_f
vinp_f += c_f1[1]
c_f1[2] += gnd

# VIN- path: VBUS- -> R_f2 -> VINM_F -> C_f2 -> GND -> u1[7]
vbus_m += r_f2[1]
r_f2[2] += vinm_f
vinm_f += c_f2[1]
c_f2[2] += gnd

# ------------------------------------------------------------------
# I2C pull-up resistors (4.7 k to VDD)
# ------------------------------------------------------------------
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# ------------------------------------------------------------------
# ALERT output: open-drain line pulled up to VDD.
# (The 8-pin symbol used here does not expose the physical ALERT pin,
#  so the pull-up also terminates the ALERT net for ERC.)
# ------------------------------------------------------------------
r_alert = R_0805(value="10k")
vdd += r_alert[1]
alert += r_alert[2]

ERC()
