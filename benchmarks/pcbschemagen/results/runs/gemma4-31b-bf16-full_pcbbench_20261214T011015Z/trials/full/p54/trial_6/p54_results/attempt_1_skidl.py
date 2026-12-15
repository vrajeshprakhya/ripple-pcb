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
vbus_sense_p = Net("VBUS_SENSE_P")
vbus_sense_n = Net("VBUS_SENSE_N")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# BQ25895 Charger
u_bq = Part("test", "BQ25895", footprint="test:BQ25895")
u_bq[1] += vbus_sense_n  # VBUS input (after shunt)
u_bq[2] += Net("D_PLUS_PROT")
u_bq[3] += Net("D_MINUS_PROT")
u_bq[4] += NC            # STAT
u_bq[5] += scl
u_bq[6] += sda
u_bq[7] += NC            # INT
u_bq[8] += NC            # OTG
u_bq[9] += gnd           # ~CE (Enable charge)
u_bq[10] += NC           # ILIM
u_bq[11] += gnd          # TS
u_bq[12] += gnd          # ~QON (Connect BAT to SYS)
u_bq[13, 14] += bat      # BAT output
u_bq[15, 16] += sys      # SYS output
u_bq[17, 18, 25] += gnd  # PGND
u_bq[19, 20] += sw       # SW node
u_bq[21] += btst         # BTST
u_bq[22] += regn         # REGN
u_bq[24] += vbus         # DSEL (Enable detection)

# BQ25895 Passives
l1 = L_0805(value="2.2uH")
l1[1] += sw
l1[2] += sys

c_boot = C_0805(value="100nF")
c_boot[1] += btst
c_boot[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

c_bq_dec = C_0805(value="100nF")
c_bq_dec[1] += vbus_sense_n
c_bq_dec[2] += gnd

# INA226 Power Monitor
u_ina = Part("test", "INA226", footprint="test:INA226")
u_ina[1] += gnd          # A1
u_ina[2] += gnd          # A0
u_ina[3] += sda
u_ina[4] += scl
u_ina[5] += vbus         # VS
u_ina[6] += gnd          # GND
u_ina[7] += vbus_sense_n # VIN-
u_ina[8] += vbus_sense_p # VIN+

# INA226 Passives
r_shunt = R_0805(value="10m")
r_shunt[1] += vbus_sense_p
r_shunt[2] += vbus_sense_n

vbus += vbus_sense_p

c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vbus
c_ina_dec[2] += gnd

# TPD4E05U06 ESD Protection
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[1] += Net("D_PLUS")
u_esd[2] += Net("D_MINUS")
u_esd[3] += gnd
u_esd[4] += NC
u_esd[5] += NC
u_esd[6] += NC
u_esd[7] += NC
u_esd[8] += gnd
u_esd[9] += NC
u_esd[10] += NC

# Connect protected lines to BQ25895
u_esd[1] += Net("D_PLUS_PROT") # Simplified routing via net
u_esd[2] += Net("D_MINUS_PROT") # Simplified routing via net
# Note: In a real circuit, D+/D- from connector go to TPD, then to BQ.
# Here we map the nets:
Net("D_PLUS") += Net("D_PLUS_PROT") # This is a conceptual simplification
Net("D_MINUS") += Net("D_MINUS_PROT")

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
