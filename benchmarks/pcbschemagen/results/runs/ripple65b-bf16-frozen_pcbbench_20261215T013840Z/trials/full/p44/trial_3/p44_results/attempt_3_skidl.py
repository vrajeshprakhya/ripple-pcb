from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd     = Net("VDD")           # 3.3 V supply rail
gnd     = Net("GND")           # Ground

vbus_p  = Net("VBUS+")         # Supply side of high-side shunt
vbus_n  = Net("VBUS-")         # Load side of high-side shunt

sda     = Net("SDA")           # I2C data
scl     = Net("SCL")           # I2C clock

alert   = Net("ALERT")         # Open-drain alert output (idle high)

vin_hp  = Net("VIN_HP")        # High-side sense node (filtered bus voltage)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# INA226 current / voltage / power monitor
# (symbol exposes pins 1-8 only)
# ------------------------------------------------------------------
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd        # A1 -> GND (address select)
u1[2] += gnd        # A0 -> GND (address select, addr = 0x40)
u1[3] += sda        # SDA (open-drain I/O)
u1[4] += scl        # SCL (open-drain input)
u1[5] += vdd        # VS (2.7 V - 5.5 V supply)
u1[6] += gnd        # GND
u1[7] += vbus_n     # VIN- (low side of shunt)
u1[8] += vin_hp     # VIN+ (high side of shunt, filtered)

# ------------------------------------------------------------------
# High-side shunt resistor: directly between VIN+ and VIN-
# ------------------------------------------------------------------
r_shunt = R_0805(value="0.1")
r_shunt[1] += vin_hp
r_shunt[2] += vbus_n

# ------------------------------------------------------------------
# Bus voltage RC filter: VBUS+ -> 10k -> VIN_HP, 100nF to GND
# ------------------------------------------------------------------
r_filt = R_0805(value="10k")
r_filt[1] += vbus_p
r_filt[2] += vin_hp

c_filt = C_0805(value="100nF")
c_filt[1] += vin_hp
c_filt[2] += gnd

# ------------------------------------------------------------------
# IC decoupling (100 nF between VS and GND)
# ------------------------------------------------------------------
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ------------------------------------------------------------------
# I2C pull-ups (4.7k on SDA and SCL)
# ------------------------------------------------------------------
r_sda = R_0805(value="4.7k")
r_sda[1] += vdd
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vdd
r_scl[2] += scl

# ------------------------------------------------------------------
# ALERT pull-up (open-drain output -> idles at VDD)
# ------------------------------------------------------------------
r_alert = R_0805(value="4.7k")
r_alert[1] += vdd
r_alert[2] += alert

ERC()
