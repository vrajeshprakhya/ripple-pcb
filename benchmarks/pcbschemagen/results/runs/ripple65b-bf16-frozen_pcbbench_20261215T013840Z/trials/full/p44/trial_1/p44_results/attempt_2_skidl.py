from skidl import *

# ---------- Nets ----------
vdd    = Net("VDD")
gnd    = Net("GND")
vbus_p = Net("VBUS+")
vbus_n = Net("VBUS-")
sda    = Net("SDA")
scl    = Net("SCL")
alert  = Net("ALERT")
vin_f  = Net("VIN_F")   # filtered VIN+ sense node

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- INA226 current/voltage/power monitor ----------
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd      # A1 address pin -> GND (default address)
u1[2] += gnd      # A0 address pin -> GND
u1[3] += sda      # SDA (open-drain I2C data)
u1[4] += scl      # SCL (I2C clock)
u1[5] += vdd      # VS (2.7V - 5.5V supply)
u1[6] += gnd      # GND
u1[7] += vbus_n   # VIN- (load side of high-side shunt)
u1[8] += vin_f    # VIN+ (supply side of shunt, filtered)
u1[9] += alert    # ALERT output (open-drain alert)

# ---------- Decoupling (100nF between VS and GND) ----------
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ---------- I2C pull-ups (4.7k on SDA and SCL) ----------
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd   += r_sda[1], r_scl[1]
sda   += r_sda[2]
scl   += r_scl[2]

# ---------- Bus voltage filtering (RC low-pass on VIN+) ----------
r_filt = R_0805(value="10k")
c_filt = C_0805(value="100nF")
vbus_p += r_filt[1]
r_filt[2] += vin_f
c_filt[1] += vin_f
c_filt[2] += gnd

ERC()
