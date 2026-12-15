from skidl import *

# Define Nets
vbus = Net("VBUS")
vbus_filtered = Net("VBUS_FILTERED") # Net after shunt resistor
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sda = Net("SDA")
scl = Net("SCL")
d_plus = Net("D+")
d_minus = Net("D-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- TPD4E05U06 ESD Protection ---
tpd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
d_plus += tpd1[1]
d_minus += tpd1[2]
tpd1[3] += gnd
tpd1[8] += gnd
tpd1[4] += NC
tpd1[5] += NC
tpd1[6] += NC
tpd1[7] += NC
tpd1[9] += NC
tpd1[10] += NC

# --- INA226 Power Monitor ---
ina1 = Part("test", "INA226", footprint="test:INA226")
ina1[5] += vbus # VS
ina1[6] += gnd  # GND
ina1[1] += gnd  # A1
ina1[2] += gnd  # A0
ina1[3] += sda
ina1[4] += scl

# Shunt Resistor for INA226
r_shunt = R_0805(value="10m")
vbus += r_shunt[1]
ina1[8] += vbus # VIN+ connected to raw VBUS
ina1[7] += r_shunt[2] # VIN- connected to filtered VBUS
vbus_filtered += r_shunt[2]

# Decoupling for INA226
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vbus
c_ina_dec[2] += gnd

# --- BQ25895 Battery Charger ---
bq1 = Part("test", "BQ25895", footprint="test:BQ25895")
bq1[1] += vbus_filtered # VBUS connected after shunt
bq1[2] += tpd1[1]       # D+
bq1[3] += tpd1[2]       # D-
bq1[5] += scl
bq1[6] += sda
bq1[17] += gnd          # PGND
bq1[18] += gnd          # PGND
bq1[25] += gnd          # PGND (Pad)

# Power Outputs
bq1[13, 14] += bat      # BAT
bq1[15, 16] += sys      # SYS
bq1[23] += sys          # PMID connected to SYS

# Switching circuit
l_sw = L_0805(value="2.2uH")
bq1[19, 20] += l_sw[1]
l_sw[2] += bat 

# Bootstrap
c_boot = C_0805(value="100nF")
bq1[21] += c_boot[1]
c_boot[2] += bq1[19]    # BTST to SW

# REGN Bypass
c_regn = C_0805(value="1uF")
bq1[22] += c_regn[1]
c_regn[2] += gnd

# Control pins
bq1[8] += gnd    # OTG disabled
bq1[9] += gnd    # CE active low
bq1[12] += gnd   # QON active low
bq1[24] += gnd   # DSEL disabled
bq1[11] += NC    # TS
bq1[10] += NC    # ILIM
bq1[4] += NC     # STAT
bq1[7] += NC     # INT

# Decoupling for BQ25895 VBUS
c_bq_dec = C_0805(value="100nF")
c_bq_dec[1] += vbus_filtered
c_bq_dec[2] += gnd

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
