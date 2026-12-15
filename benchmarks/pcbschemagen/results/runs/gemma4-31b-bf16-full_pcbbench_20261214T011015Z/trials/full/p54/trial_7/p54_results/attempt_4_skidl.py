from skidl import *

# Define Nets
vbus = Net("VBUS")
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sda = Net("SDA")
scl = Net("SCL")
sw = Net("SW")
btst = Net("BTST")
regn = Net("REGN")
d_plus = Net("D_PLUS")
d_minus = Net("D_MINUS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- BQ25895 Charger ---
u_bq = Part("test", "BQ25895", footprint="test:BQ25895")
u_bq[1] += vbus            # VBUS
u_bq[17] += gnd            # PGND
u_bq[18] += gnd            # PGND
u_bq[25] += gnd            # PGND (pad)
u_bq[13] += bat            # BAT
u_bq[14] += bat            # BAT
u_bq[15] += sys            # SYS
u_bq[16] += sys            # SYS
u_bq[19] += sw             # SW
u_bq[20] += sw             # SW
u_bq[5] += scl             # SCL
u_bq[6] += sda             # SDA
u_bq[2] += d_plus          # D+
u_bq[3] += d_minus         # D-
u_bq[9] += gnd             # ~CE
u_bq[12] += gnd            # ~QON
u_bq[22] += regn           # REGN
u_bq[21] += btst           # BTST
u_bq[24] += gnd            # DSEL

# Mark unused BQ25895 pins as NC for ERC
u_bq[4] += NC              # STAT
u_bq[7] += NC              # ~INT
u_bq[8] += NC              # OTG
u_bq[23] += NC             # PMID

# BQ25895 Passives
l_buck = L_0805(value="2.2uH")
l_buck[1] += sw
l_buck[2] += bat

c_btst = C_0805(value="100nF")
c_btst[1] += btst
c_btst[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

r_ilim = R_0805(value="10k")
u_bq[10] += r_ilim[1]
r_ilim[2] += gnd

r_ts = R_0805(value="10k")
u_bq[11] += r_ts[1]
r_ts[2] += vbus

# BQ25895 Decoupling
c_bq_dec = C_0805(value="100nF")
c_bq_dec[1] += vbus
c_bq_dec[2] += gnd

# --- INA226 Power Monitor ---
u_ina = Part("test", "INA226", footprint="test:INA226")
u_ina[5] += vbus           # VS
u_ina[6] += gnd            # GND
u_ina[3] += sda            # SDA
u_ina[4] += scl            # SCL
u_ina[1] += gnd            # A1
u_ina[2] += gnd            # A0

# Shunt Resistor for current sensing
r_shunt = R_0805(value="10m")
bat += r_shunt[1]
u_ina[8] += r_shunt[1]     # VIN+
u_ina[7] += r_shunt[2]     # VIN-
bat_final = Net("BAT_FINAL")
bat_final += r_shunt[2]

# INA226 Decoupling
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vbus
c_ina_dec[2] += gnd

# --- TPD4E05U06 ESD Protection ---
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[3] += gnd
u_esd[8] += gnd
u_esd[1] += d_plus         # D1+
u_esd[2] += d_minus        # D1-
u_esd[4] += NC
u_esd[5] += NC
u_esd[6] += NC
u_esd[7] += NC
u_esd[9] += NC
u_esd[10] += NC

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1]
r_sda[2] += sda
vbus += r_scl[1]
r_scl[2] += scl

# --- Bulk Capacitance ---
c_vbus_bulk = C_0805(value="10uF")
c_vbus_bulk[1] += vbus
c_vbus_bulk[2] += gnd

c_bat_bulk = C_0805(value="10uF")
c_bat_bulk[1] += bat
c_bat_bulk[2] += gnd

c_sys_bulk = C_0805(value="10uF")
c_sys_bulk[1] += sys
c_sys_bulk[2] += gnd

ERC()
