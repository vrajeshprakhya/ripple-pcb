from skidl import *

# Nets
vbus = Net("VBUS")
vbus_sense = Net("VBUS_SENSE")
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sda = Net("SDA")
scl = Net("SCL")
sw = Net("SW")
btst = Net("BTST")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# USB ESD Protection
tpd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tpd1[3, 8] += gnd
# D+ and D- paths
d_plus = Net("D_PLUS")
d_minus = Net("D_MINUS")
# Input side (from connector) to TPD
# TPD to BQ25895
tpd1[1] += d_plus
tpd1[2] += d_minus
tpd1[4] += NC
tpd1[5] += NC
tpd1[6, 7, 9, 10] += NC

# Power Monitor (INA226)
ina1 = Part("test", "INA226", footprint="test:INA226")
ina1[6] += gnd
ina1[5] += vbus
ina1[1, 2] += gnd  # A0, A1 to GND
ina1[3] += sda
ina1[4] += scl

# Shunt Resistor for INA226
r_shunt = R_0805(value="10m") # Low value shunt
vbus += r_shunt[1]
r_shunt[2] += ina1[7] # VIN-
ina1[8] += vbus       # VIN+ (Directly to VBUS for high side)
# Correction: Shunt should be between VBUS and the charger input
vbus_net_in = Net("VBUS_IN")
vbus += r_shunt[1]
r_shunt[2] += vbus_sense
ina1[8] += vbus
ina1[7] += vbus_sense

# Charger (BQ25895)
bq1 = Part("test", "BQ25895", footprint="test:BQ25895")
bq1[1] += vbus_sense
bq1[2] += d_plus
bq1[3] += d_minus
bq1[5] += scl
bq1[6] += sda
bq1[17, 18, 25] += gnd
bq1[19, 20] += sw
bq1[15, 16] += sys
bq1[13, 14] += bat
bq1[9] += gnd    # ~CE
bq1[12] += gnd   # ~QON
bq1[24] += NC    # DSEL

# BQ25895 Support Circuitry
l1 = L_0805(value="2.2uH")
sw += l1[1]
l1[2] += sys

c_boot = C_0805(value="100nF")
bq1[21] += c_boot[1]
c_boot[2] += sw

c_regn = C_0805(value="1uF")
bq1[22] += c_regn[1]
c_regn[2] += gnd

r_ilim = R_0805(value="10k")
bq1[10] += r_ilim[1]
r_ilim[2] += gnd

r_ts = R_0805(value="10k")
bq1[11] += r_ts[1]
r_ts[2] += gnd

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Decoupling and Bulk Caps
c_vbus = C_0805(value="10uF")
c_vbus[1] += vbus
c_vbus[2] += gnd

c_sys = C_0805(value="10uF")
c_sys[1] += sys
c_sys[2] += gnd

c_bat = C_0805(value="10uF")
c_bat[1] += bat
c_bat[2] += gnd

c_dec_bq = C_0805(value="100nF")
c_dec_bq[1] += vbus_sense
c_dec_bq[2] += gnd

c_dec_ina = C_0805(value="100nF")
c_dec_ina[1] += vbus
c_dec_ina[2] += gnd

# Unused BQ pins
bq1[4] += NC # STAT
bq1[7] += NC # INT
bq1[8] += NC # OTG
bq1[23] += NC # PMID

ERC()
