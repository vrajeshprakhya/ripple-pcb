from skidl import *

# ===================== Nets =====================
vdd    = Net("VDD")
gnd    = Net("GND")
vbus_p = Net("VBUS+")
vbus_n = Net("VBUS-")
sda    = Net("SDA")
scl    = Net("SCL")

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
u1[8] += vbus_p     # VIN+ -> supply side of shunt

# ===================== High-Side Shunt Resistor =====================
# Shunt directly between sense_plus (VIN+) and sense_minus (VIN-)
r_shunt = R_0805(value="0.1")
u1[8] += r_shunt[1]     # VIN+ -> shunt
r_shunt[2] += u1[7]     # shunt -> VIN-

# ===================== Bus Voltage RC Filter =====================
# Filter on the VIN+ measurement path: VBUS+ -> R_filt -> VIN+
r_filt = R_0805(value="10k")
c_filt = C_0805(value="100nF")
vbus_p += r_filt[1]     # VBUS+ -> filter series resistor
r_filt[2] += u1[8]      # filter -> INA226 VIN+
u1[8] += c_filt[1]      # filter cap from VIN+ ...
c_filt[2] += gnd        # ... to GND

# ===================== Decoupling Capacitor =====================
c_dec = C_0805(value="100nF")
u1[5] += c_dec[1]       # VS -> 100nF
c_dec[2] += gnd         # 100nF -> GND

# ===================== I2C Pull-Up Resistors =====================
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd += r_sda[1], r_scl[1]   # VDD -> pull-ups
sda += r_sda[2]             # pull-up -> SDA
scl += r_scl[2]             # pull-up -> SCL

ERC()
