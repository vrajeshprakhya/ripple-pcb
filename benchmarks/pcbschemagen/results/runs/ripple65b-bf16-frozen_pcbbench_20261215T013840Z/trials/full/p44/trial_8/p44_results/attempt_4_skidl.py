from skidl import *

# ---------- Nets ----------
vdd     = Net("VDD")
gnd     = Net("GND")
vbus_p  = Net("VBUS+")
vbus_n  = Net("VBUS-")
sda     = Net("SDA")
scl     = Net("SCL")
vin_p   = Net("VIN+")
vin_m   = Net("VIN-")

# ---------- INA226 ----------
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd              # A1 -> GND (address 0x40)
u1[2] += gnd              # A0 -> GND
u1[3] += sda              # SDA
u1[4] += scl              # SCL
u1[5] += vdd              # VS
u1[6] += gnd              # GND
u1[7] += vin_m            # VIN- (sense_minus)
u1[8] += vin_p            # VIN+ (sense_plus)

# ---------- Shunt resistor (high-side, between sense_plus and sense_minus) ----------
r_shunt = Part("test", "R", value="0.1", footprint="test:R_0805")
vin_p += r_shunt[1]
r_shunt[2] += vin_m

# ---------- Bus voltage RC filter on VIN+ (before shunt) ----------
r_filt = Part("test", "R", value="10k", footprint="test:R_0805")
c_filt = Part("test", "C", value="100nF", footprint="test:C_0805")
vbus_p += r_filt[1]
r_filt[2] += vin_p
vin_p += c_filt[1]
c_filt[2] += gnd

# ---------- Load return (VIN- side of shunt to VBUS-) ----------
vin_m += vbus_n

# ---------- IC decoupling (100nF between VS and GND) ----------
c_dec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_dec[1] += vdd
c_dec[2] += gnd

# ---------- I2C pull-ups (4.7k on SDA and SCL) ----------
r_sda = Part("test", "R", value="4.7k", footprint="test:R_0805")
r_scl = Part("test", "R", value="4.7k", footprint="test:R_0805")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
