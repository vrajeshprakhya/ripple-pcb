from skidl import *

# ===================== Nets =====================
vdd    = Net("VDD")
gnd    = Net("GND")
vbus_p = Net("VBUS+")
vbus_n = Net("VBUS-")
sda    = Net("SDA")
scl    = Net("SCL")
alert  = Net("ALERT")
vin_f  = Net("VIN_FILTERED")

# ===================== Passive Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== INA226 Current/Voltage Monitor =====================
u1 = Part("test", "INA226", footprint="test:INA226")
u1[1] += gnd        # A1 -> GND (I2C address 0x40)
u1[2] += gnd        # A0 -> GND
u1[3] += sda        # SDA (open-drain I/O)
u1[4] += scl        # SCL (open-drain input)
u1[5] += vdd        # VS (3.3V supply)
u1[6] += gnd        # GND
u1[7] += vbus_n     # VIN- -> load side of shunt
u1[8] += vin_f      # VIN+ -> filtered bus voltage

# ===================== High-Side Shunt Resistor =====================
r_shunt = R_0805(value="0.1")
vbus_p += r_shunt[1]     # VBUS+ -> shunt
r_shunt[2] += vbus_n     # shunt -> VBUS- (load side)

# ===================== Bus Voltage RC Filter =====================
r_filt = R_0805(value="10k")
c_filt = C_0805(value="100nF")
vbus_p += r_filt[1]      # VBUS+ -> filter series resistor
r_filt[2] += vin_f       # filter -> INA226 VIN+
vin_f += c_filt[1]       # filter cap from VIN+ ...
c_filt[2] += gnd         # ... to GND

# ===================== Decoupling Capacitor =====================
c_dec = C_0805(value="100nF")
u1[5] += c_dec[1]        # VS -> 100nF
c_dec[2] += gnd          # 100nF -> GND

# ===================== I2C Pull-Up Resistors =====================
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]   # VDD -> pull-ups
sda += r_sda[2]             # pull-up -> SDA
scl += r_scl[2]             # pull-up -> SCL

ERC()
