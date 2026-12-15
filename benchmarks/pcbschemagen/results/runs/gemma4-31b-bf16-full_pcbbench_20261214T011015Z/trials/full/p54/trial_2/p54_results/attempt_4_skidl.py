from skidl import *

# Nets
vbus = Net("VBUS")
vbus_sense_plus = Net("VBUS_SENSE_PLUS")
vbus_sense_minus = Net("VBUS_SENSE_MINUS")
vbus_bq_supply = Net("VBUS_BQ_SUPPLY")
bat = Net("BAT")
sys = Net("SYS")
gnd = Net("GND")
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
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[3, 8] += gnd
d_plus = Net("D_PLUS")
d_minus = Net("D_MINUS")
u_esd[1] += d_plus
u_esd[2] += d_minus
u_esd[4, 5, 6, 7, 9, 10] += NC

# --- Power Monitor (INA226) ---
u_ina = Part("test", "INA226", footprint="test:INA226")
u_ina[5] += vbus # VS
u_ina[6] += gnd  # GND
u_ina[1, 2] += gnd # Address pins A0, A1
u_ina[3] += sda
u_ina[4] += scl

# Shunt Topology: VBUS -> VIN+ -> R_shunt -> VIN-
# We connect VIN+ to the supply side and VIN- to the load side of the shunt
vbus += u_ina[8] # VIN+
vbus_sense_plus += u_ina[8]

r_shunt = R_0805(value="10m")
vbus_sense_plus += r_shunt[1]
r_shunt[2] += vbus_sense_minus

u_ina[7] += vbus_sense_minus # VIN-

# Role Separator: Use a 0R resistor to separate sense_minus from supply_vdd
r_sep = R_0805(value="0")
vbus_sense_minus += r_sep[1]
r_sep[2] += vbus_bq_supply

# --- Battery Charger (BQ25895) ---
u_bq = Part("test", "BQ25895", footprint="test:BQ25895")
u_bq[1] += vbus_bq_supply # VBUS input
u_bq[2] += d_plus
u_bq[3] += d_minus
u_bq[4] += NC # STAT
u_bq[5] += scl
u_bq[6] += sda
u_bq[7] += NC # INT
u_bq[8] += NC # OTG
u_bq[9] += gnd # ~CE
u_bq[12] += gnd # ~QON
u_bq[13, 14] += bat # BAT
u_bq[15, 16] += sys # SYS
u_bq[17, 18, 25] += gnd # PGND
u_bq[19, 20] += sw # SW
u_bq[21] += btst # BTST
u_bq[22] += regn # REGN
u_bq[23] += NC # PMID
u_bq[24] += NC # DSEL

# BQ25895 Support Circuitry
l_sw = L_0805(value="2.2uH")
sw += l_sw[1]
l_sw[2] += bat

c_bst = C_0805(value="100nF")
btst += c_bst[1]
sw += c_bst[2]

c_regn = C_0805(value="1uF")
regn += c_regn[1]
gnd += c_regn[2]

r_ilim = R_0805(value="10k")
u_bq[10] += r_ilim[1]
r_ilim[2] += gnd

r_ts = R_0805(value="10k")
u_bq[11] += r_ts[1]
r_ts[2] += regn

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# --- Decoupling ---
c_vbus_bq = C_0805(value="100nF")
vbus_bq_supply += c_vbus_bq[1]
gnd += c_vbus_bq[2]

c_vbus_ina = C_0805(value="100nF")
vbus += c_vbus_ina[1]
gnd += c_vbus_ina[2]

ERC()
