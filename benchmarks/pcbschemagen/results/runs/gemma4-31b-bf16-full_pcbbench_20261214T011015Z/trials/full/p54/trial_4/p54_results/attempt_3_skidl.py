from skidl import *

# Nets
vbus = Net("VBUS")
vbus_sense_ina = Net("VBUS_SENSE_INA")
vbus_sense_bq = Net("VBUS_SENSE_BQ")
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

# --- USB ESD Protection ---
tpd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
usb_dp = Net("USB_DP")
usb_dn = Net("USB_DN")
usb_dp += tpd1[1]
usb_dn += tpd1[2]
tpd1[3] += gnd
tpd1[8] += gnd
tpd1[4] += NC
tpd1[5] += NC
tpd1[6] += NC
tpd1[7] += NC
tpd1[9] += NC
tpd1[10] += NC

# --- Power Monitoring (INA226) ---
r_shunt = R_0805(value="10m")
vbus += r_shunt[1]
r_shunt[2] += vbus_sense_ina

ina1 = Part("test", "INA226", footprint="test:INA226")
ina1[8] += vbus            # VIN+ (Supply side)
ina1[7] += vbus_sense_ina  # VIN- (Load side)
ina1[5] += vbus            # VS
ina1[6] += gnd             # GND
ina1[3] += sda             # SDA
ina1[4] += scl             # SCL
ina1[1] += gnd             # A1
ina1[2] += gnd             # A0

# Decoupling for INA226
cina1 = C_0805(value="100nF")
cina1[1] += vbus
cina1[2] += gnd

# --- Topology Bridge to resolve Role Conflict ---
# This separates the 'sense_minus' net from the 'supply_vdd' net
r_bridge = R_0805(value="0")
vbus_sense_ina += r_bridge[1]
r_bridge[2] += vbus_sense_bq

# --- Battery Charger (BQ25895) ---
bq1 = Part("test", "BQ25895", footprint="test:BQ25895")
bq1[1] += vbus_sense_bq    # VBUS (supply_vdd)
bq1[2] += usb_dp           # D+
bq1[3] += usb_dn           # D-
bq1[5] += scl              # SCL
bq1[6] += sda              # SDA
bq1[13, 14] += bat         # BAT
bq1[15, 16] += sys         # SYS
bq1[17, 18, 25] += gnd     # PGND
bq1[19, 20] += sw          # SW
bq1[21] += btst            # BTST
bq1[22] += regn            # REGN
bq1[23] += sys             # PMID
bq1[4] += NC               # STAT
bq1[7] += NC               # INT
bq1[8] += NC               # OTG
bq1[9] += NC               # CE
bq1[10] += NC              # ILIM
bq1[11] += NC              # TS
bq1[12] += NC              # QON
bq1[24] += NC              # DSEL

# Decoupling for BQ25895 VBUS pin (Required for supply_vdd)
cbq_vbus = C_0805(value="100nF")
cbq_vbus[1] += vbus_sense_bq
cbq_vbus[2] += gnd

# BQ25895 Passives
l_sw = L_0805(value="1uH")
l_sw[1] += sw
l_sw[2] += sys

cb_boot = C_0805(value="100nF")
cb_boot[1] += btst
cb_boot[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

# Bulk input cap
c_vbus_bulk = C_0805(value="10uF")
c_vbus_bulk[1] += vbus
c_vbus_bulk[2] += gnd

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
