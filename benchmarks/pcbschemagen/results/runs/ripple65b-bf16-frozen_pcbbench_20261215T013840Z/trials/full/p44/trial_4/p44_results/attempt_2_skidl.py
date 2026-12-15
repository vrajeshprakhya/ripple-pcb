from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd         = Net("VDD")
gnd         = Net("GND")
vbus_p      = Net("VBUS+")
vbus_n      = Net("VBUS-")
sda         = Net("SDA")
scl         = Net("SCL")
alert       = Net("ALERT")
vbus_sense  = Net("VBUS_SENSE")

# ------------------------------------------------------------------
# Part templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# INA226 power monitor
# ------------------------------------------------------------------
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd          # A1 -> GND (address select)
u1[2] += gnd          # A0 -> GND (address select)
u1[3] += sda          # SDA (open-drain I/O)
u1[4] += scl          # SCL (open-drain input)
u1[5] += vdd          # VS  (2.7V - 5.5V supply)
u1[6] += gnd          # GND
u1[7] += vbus_n       # VIN- (load side of shunt)
u1[8] += vbus_sense   # VIN+ (supply side of shunt, filtered)
u1[9] += alert        # ALERT (open-drain alert output)

# ------------------------------------------------------------------
# Decoupling capacitor for INA226 (100 nF between VS and GND)
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ------------------------------------------------------------------
# High-side shunt resistor between VBUS+ and VBUS-
# ------------------------------------------------------------------
r_shunt = R_0805(value="1k")
r_shunt[1] += vbus_p
r_shunt[2] += vbus_n

# ------------------------------------------------------------------
# I2C pull-up resistors (4.7k) on SDA and SCL to VDD
# ------------------------------------------------------------------
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# ------------------------------------------------------------------
# Bus voltage RC filter on the VIN+ sense line
# ------------------------------------------------------------------
r_filt = R_0805(value="100")
c_filt = C_0805(value="100nF")
vbus_p     += r_filt[1]   # series resistor from bus
r_filt[2]  += vbus_sense  # filtered sense node
vbus_sense += c_filt[1]   # filter capacitor to ground
c_filt[2]  += gnd
vbus_sense += u1[8]       # into INA226 VIN+

ERC()
