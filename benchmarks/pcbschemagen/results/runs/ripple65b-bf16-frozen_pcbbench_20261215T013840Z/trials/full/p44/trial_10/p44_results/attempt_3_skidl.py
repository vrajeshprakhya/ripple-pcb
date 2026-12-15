from skidl import *

# =========================================================
#  I2C Power Monitor using INA226
#  High-Side Shunt (between VIN+ and VIN-) + Bus Voltage Filter
# =========================================================

# ---------- Nets ----------
vdd    = Net("VDD")          # 3.3V supply
gnd    = Net("GND")          # Ground
vbus_p = Net("VBUS+")        # High-side bus input
vbus_n = Net("VBUS-")        # Low-side bus output (load side)
sda    = Net("SDA")          # I2C data
scl    = Net("SCL")          # I2C clock
alert  = Net("ALERT")        # Alert output (open-drain, pulled up)
vin_f  = Net("VIN_FILTER")   # Filtered high-side bus voltage into INA226

# ---------- INA226 Power Monitor ----------
ina = Part("test", "INA226", footprint="test:INA226")
ina[1] += gnd                # A1 -> GND (address 0x40)
ina[2] += gnd                # A0 -> GND
ina[3] += sda                # SDA
ina[4] += scl                # SCL
ina[5] += vdd                # VS (3.3V)
ina[6] += gnd                # GND
ina[7] += vbus_n             # VIN- -> load side of shunt
ina[8] += vin_f              # VIN+ -> filtered high side

# ---------- Decoupling (mandatory 100nF per IC) ----------
c_dec = Part("test", "C", value="100nF", footprint="test:C_0805")
c_dec[1] += vdd
c_dec[2] += gnd

# ---------- I2C Pull-ups (4.7k on SDA and SCL) ----------
r_sda = Part("test", "R", value="4.7k", footprint="test:R_0805")
r_scl = Part("test", "R", value="4.7k", footprint="test:R_0805")
vdd += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# ---------- High-Side Shunt Resistor ----------
# Placed directly between INA226 VIN+ (pin 8) and VIN- (pin 7)
r_shunt = Part("test", "R", value="1k", footprint="test:R_0805")
r_shunt[1] += ina[8]         # Shunt high side -> INA226 VIN+
r_shunt[2] += ina[7]         # Shunt low side  -> INA226 VIN-

# ---------- Bus Voltage RC Filter on High-Side Input ----------
# 10k series + 100nF to GND -> fc ~ 159 Hz
r_filt = Part("test", "R", value="10k", footprint="test:R_0805")
c_filt = Part("test", "C", value="100nF", footprint="test:C_0805")
r_filt[1] += vbus_p          # VBUS+ (bus supply side)
r_filt[2] += vin_f           # Filtered node -> INA226 VIN+
c_filt[1] += vin_f
c_filt[2] += gnd

# ---------- ALERT Output Pull-up ----------
r_alert = Part("test", "R", value="10k", footprint="test:R_0805")
r_alert[1] += vdd
r_alert[2] += alert

ERC()
