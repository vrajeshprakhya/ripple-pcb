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

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- USB ESD Protection ---
tpd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tpd[3, 8] += gnd
# D+ path: VBUS_D+ -> TPD[1] -> BQ[2]
# D- path: VBUS_D- -> TPD[2] -> BQ[3]
d_plus = Net("D+")
d_minus = Net("D-")
d_plus += tpd[1]
d_minus += tpd[2]
tpd[4, 5] += NC # Unused channels
tpd[6, 7, 9, 10] += NC

# --- Power Monitor (INA226) ---
ina = Part("test", "INA226", footprint="test:INA226")
r_shunt = R_0805(value="10m") # Shunt resistor for current sensing
vbus += r_shunt[1]
r_shunt[2] += vbus_sense

ina[8] += vbus       # VIN+
ina[7] += vbus_sense # VIN-
ina[5] += vbus       # VS
ina[6] += gnd        # GND
ina[1, 2] += gnd     # A1, A0 (Address 0x40)
ina[3] += sda
ina[4] += scl

# Decoupling for INA226
cina = C_0805(value="100nF")
cina[1] += vbus
cina[2] += gnd

# --- Battery Charger (BQ25895) ---
bq = Part("test", "BQ25895", footprint="test:BQ25895")
bq[1] += vbus_sense  # VBUS input
bq[2] += d_plus      # D+
bq[3] += d_minus     # D-
bq[4] += NC          # STAT
bq[5] += scl         # SCL
bq[6] += sda         # SDA
bq[7] += NC          # INT
bq[8] += gnd         # OTG (Disabled)
bq[9] += gnd         # ~CE (Enabled)
bq[10] += gnd        # ILIM (Default)
bq[11] += bq[22]     # TS tied to REGN to simulate NTC present
bq[12] += gnd        # ~QON (Enabled)
bq[13, 14] += bat    # BAT
bq[15, 16] += sys    # SYS
bq[17, 18, 25] += gnd # PGND
bq[19, 20] += sw     # SW
bq[24] += vbus_sense # DSEL (Enable detection)

# BQ25895 Passives
l1 = L_0805(value="2.2uH")
sw += l1[1]
l1[2] += bat # Simplified buck output to BAT

c_bst = C_0805(value="100nF")
c_bst[1] += bq[21] # BTST
c_bst[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += bq[22] # REGN
c_regn[2] += gnd

# Decoupling for BQ25895
cbq = C_0805(value="100nF")
cbq[1] += vbus_sense
cbq[2] += gnd

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
