from skidl import *

# Nets
vbus = Net("VBUS")
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sda = Net("SDA")
scl = Net("SCL")
sw = Net("SW")
btst = Net("BTST")
regn = Net("REGN")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- ESD Protection ---
tpd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
usb_dp = Net("USB_DP")
usb_dn = Net("USB_DN")
usb_dp += tpd1[1]
usb_dn += tpd1[2]
tpd1[3] += gnd
tpd1[8] += gnd
# Pins 6, 7, 9, 10 are NC

# --- Power Monitoring (INA226) ---
# Shunt resistor for current sensing on VBUS
r_shunt = R_0805(value="10m") 
vbus += r_shunt[1]
vbus_sensed = Net("VBUS_SENSED")
r_shunt[2] += vbus_sensed

ina1 = Part("test", "INA226", footprint="test:INA226")
ina1[8] += vbus_sensed # VIN+
ina1[7] += vbus_sensed # VIN- (Simplified for voltage sensing, usually shunt is between 8 and 7)
# Correcting shunt: VBUS -> VIN+ -> R_shunt -> VIN- -> BQ25895
# Let's redo the shunt connection
vbus += ina1[8]
ina1[7] += r_shunt[1]
r_shunt[2] += vbus_sensed # vbus_sensed is now the input to BQ25895

ina1[5] += vbus # VS
ina1[6] += gnd  # GND
ina1[1] += gnd  # A1
ina1[2] += gnd  # A0
ina1[3] += sda
ina1[4] += scl

# Decoupling for INA226
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vbus
c_ina_dec[2] += gnd

# --- Battery Charger (BQ25895) ---
bq1 = Part("test", "BQ25895", footprint="test:BQ25895")
bq1[1] += vbus_sensed # VBUS
bq1[2] += usb_dp       # D+
bq1[3] += usb_dn       # D-
bq1[5] += scl
bq1[6] += sda
bq1[17] += gnd
bq1[18] += gnd
bq1[25] += gnd

# Power Path
bq1[13, 14] += bat
bq1[15, 16] += sys

# Switching circuit
bq1[19, 20] += sw
l1 = L_0805(value="1uH")
sw += l1[1]
l1[2] += sys # Simplified buck output to SYS

# Bootstrap
c_boot = C_0805(value="100nF")
c_boot[1] += btst
c_boot[2] += sw
bq1[21] += btst

# REGN Bypass
c_regn = C_0805(value="1uF")
bq1[22] += regn
regn += c_regn[1]
c_regn[2] += gnd

# Control Pins
bq1[9] += gnd # ~CE (Active Low, GND = Enabled)
bq1[8] += gnd # OTG (Disabled)
bq1[12] += gnd # ~QON (Active Low)
bq1[24] += vbus # DSEL (Enable detection)
bq1[11] += gnd # TS (Simplified: tie to GND if no NTC)
bq1[10] += gnd # ILIM

# Decoupling for BQ25895
c_bq_dec = C_0805(value="100nF")
c_bq_dec[1] += vbus_sensed
c_bq_dec[2] += gnd

# Unused BQ pins
bq1[4] += NC # STAT
bq1[7] += NC # ~INT

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
