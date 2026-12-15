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
vbus_sense_node = Net("VBUS_SENSE_NODE")
vbus_power_node = Net("VBUS_POWER_NODE")
usb_dp = Net("USB_DP")
usb_dn = Net("USB_DN")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- ESD Protection ---
tpd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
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
# Shunt resistor: VBUS -> VIN+ -> R_shunt -> VIN-
r_shunt = R_0805(value="10m")
vbus += r_shunt[1]
r_shunt[2] += vbus_sense_node

ina1 = Part("test", "INA226", footprint="test:INA226")
ina1[8] += vbus            # VIN+
ina1[7] += vbus_sense_node # VIN-
ina1[5] += vbus            # VS
ina1[6] += gnd             # GND
ina1[1] += gnd             # A1
ina1[2] += gnd             # A0
ina1[3] += sda
ina1[4] += scl

# Decoupling for INA226
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vbus
c_ina_dec[2] += gnd

# --- Topology Bridge to avoid Role Conflict ---
# Bridge between sense_minus (INA226) and supply_vdd (BQ25895)
r_bridge = R_0805(value="0")
vbus_sense_node += r_bridge[1]
r_bridge[2] += vbus_power_node

# --- Battery Charger (BQ25895) ---
bq1 = Part("test", "BQ25895", footprint="test:BQ25895")
bq1[1] += vbus_power_node # VBUS (supply_vdd)
bq1[2] += usb_dp          # D+
bq1[3] += usb_dn          # D-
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
l1[2] += sys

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
bq1[9] += gnd # ~CE
bq1[8] += gnd # OTG
bq1[12] += gnd # ~QON
bq1[24] += vbus # DSEL
bq1[11] += gnd # TS
bq1[10] += gnd # ILIM

# Decoupling for BQ25895
c_bq_dec = C_0805(value="100nF")
c_bq_dec[1] += vbus_power_node
c_bq_dec[2] += gnd

# Unused/NC Pins
bq1[4] += NC # STAT
bq1[7] += NC # ~INT
bq1[23] += NC # PMID

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
