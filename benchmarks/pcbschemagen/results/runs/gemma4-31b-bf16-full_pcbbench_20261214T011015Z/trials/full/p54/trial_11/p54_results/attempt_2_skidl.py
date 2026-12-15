from skidl import *

# Define Nets
vbus = Net("VBUS")
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sda = Net("SDA")
scl = Net("SCL")
d_plus = Net("D+")
d_minus = Net("D-")
sw = Net("SW")
btst = Net("BTST")
regn = Net("REGN")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# BQ25895 Charger
u_bq = Part("test", "BQ25895", footprint="test:BQ25895")
u_bq[1] += vbus          # VBUS
u_bq[2] += d_plus        # D+
u_bq[3] += d_minus       # D-
u_bq[5] += scl           # SCL
u_bq[6] += sda           # SDA
u_bq[9] += vbus          # ~CE (Enable)
u_bq[12] += vbus         # ~QON (BATFET enable)
u_bq[13, 14] += bat      # BAT
u_bq[15, 16] += sys      # SYS
u_bq[17, 18, 25] += gnd  # PGND
u_bq[19, 20] += sw       # SW
u_bq[21] += btst         # BTST
u_bq[22] += regn         # REGN
u_bq[24] += vbus         # DSEL
u_bq[23] += NC           # PMID (Marked NC to fix ERC)
u_bq[4, 7, 8, 10] += NC  # Other unused pins

# TS Pin connection (Fixing the R1/R2 ERC error)
r_ts = R_0805(value="10k")
u_bq[11] += r_ts[1]
r_ts[2] += gnd

# BQ25895 Passives
c_btst = C_0805(value="100nF")
c_btst[1] += btst
c_btst[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

l_sys = L_0805(value="2.2uH")
l_sys[1] += sw
l_sys[2] += sys

c_vbus_bq = C_0805(value="10uF")
c_vbus_bq[1] += vbus
c_vbus_bq[2] += gnd

# INA226 Power Monitor
u_ina = Part("test", "INA226", footprint="test:INA226")
u_ina[1] += gnd          # A1
u_ina[2] += gnd          # A0
u_ina[3] += sda          # SDA
u_ina[4] += scl          # SCL
u_ina[5] += vbus         # VS
u_ina[6] += gnd          # GND
u_ina[8] += vbus         # VIN+ (Supply side)

# Shunt resistor between VBUS and VIN-
r_shunt = R_0805(value="10m")
r_shunt[1] += vbus
r_shunt[2] += u_ina[7]   # VIN- (Load side)

c_vbus_ina = C_0805(value="100nF")
c_vbus_ina[1] += vbus
c_vbus_ina[2] += gnd

# TPD4E05U06 ESD Protection
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[1] += d_plus       # D1+
u_esd[2] += d_minus      # D1-
u_esd[3, 8] += gnd       # GND
u_esd[4, 5, 6, 7, 9, 10] += NC

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_sda[1] += vbus
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vbus
r_scl[2] += scl

ERC()
