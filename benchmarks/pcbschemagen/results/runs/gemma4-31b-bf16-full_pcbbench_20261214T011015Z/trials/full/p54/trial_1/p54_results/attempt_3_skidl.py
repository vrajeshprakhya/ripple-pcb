from skidl import *

# Nets
vbus = Net("VBUS")
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sda = Net("SDA")
scl = Net("SCL")
sw = Net("SW")
vbus_sense = Net("VBUS_SENSE")
vbus_bq = Net("VBUS_BQ")
d_plus = Net("D+")
d_minus = Net("D-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- USB ESD Protection ---
tpd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tpd[3, 8] += gnd
tpd[1] += d_plus
tpd[2] += d_minus
tpd[4, 5, 6, 7, 9, 10] += NC

# --- Power Monitor (INA226) ---
ina = Part("test", "INA226", footprint="test:INA226")
r_shunt = R_0805(value="10m")
vbus += r_shunt[1]
r_shunt[2] += vbus_sense

ina[8] += vbus       # VIN+
ina[7] += vbus_sense # VIN- (sense_minus)
ina[5] += vbus       # VS
ina[6] += gnd        # GND
ina[1, 2] += gnd     # A1, A0
ina[3] += sda
ina[4] += scl

# Decoupling for INA226
cina = C_0805(value="100nF")
cina[1] += vbus
cina[2] += gnd

# --- Bridge to resolve role conflict (sense_minus vs supply_vdd) ---
r_bridge = R_0805(value="0")
vbus_sense += r_bridge[1]
r_bridge[2] += vbus_bq

# --- Battery Charger (BQ25895) ---
bq = Part("test", "BQ25895", footprint="test:BQ25895")
bq[1] += vbus_bq     # VBUS (supply_vdd)
bq[2] += d_plus      # D+
bq[3] += d_minus     # D-
bq[4] += NC          # STAT
bq[5] += scl         # SCL
bq[6] += sda         # SDA
bq[7] += NC          # INT
bq[8] += gnd         # OTG
bq[9] += gnd         # ~CE
bq[10] += gnd        # ILIM
bq[11] += bq[22]     # TS tied to REGN
bq[12] += gnd        # ~QON
bq[13, 14] += bat    # BAT
bq[15, 16] += sys    # SYS
bq[17, 18, 25] += gnd # PGND
bq[19, 20] += sw     # SW
bq[23] += sys        # PMID
bq[24] += vbus_bq    # DSEL

# BQ25895 Passives
l1 = L_0805(value="2.2uH")
sw += l1[1]
l1[2] += bat

c_bst = C_0805(value="100nF")
c_bst[1] += bq[21] # BTST
c_bst[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += bq[22] # REGN
c_regn[2] += gnd

# Decoupling for BQ25895
cbq = C_0805(value="100nF")
cbq[1] += vbus_bq
cbq[2] += gnd

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
