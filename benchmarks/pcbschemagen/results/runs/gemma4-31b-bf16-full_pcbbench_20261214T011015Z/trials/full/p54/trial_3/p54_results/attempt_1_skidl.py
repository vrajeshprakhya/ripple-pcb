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
d_plus = Net("D+")
d_minus = Net("D-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- BQ25895 Charger ---
u_bq = Part("test", "BQ25895", footprint="test:BQ25895")
u_bq[1] += vbus             # VBUS
u_bq[2] += d_plus           # D+
u_bq[3] += d_minus          # D-
u_bq[4] += NC               # STAT
u_bq[5] += scl              # SCL
u_bq[6] += sda              # SDA
u_bq[7] += NC               # INT
u_bq[8] += gnd              # OTG (Disable boost)
u_bq[9] += gnd              # ~CE (Enable charge)
u_bq[10] += NC              # ILIM
u_bq[11] += gnd             # TS (Tie to GND if no NTC)
u_bq[12] += gnd             # ~QON (Enable BATFET)
u_bq[13, 14] += bat         # BAT
u_bq[15, 16] += sys         # SYS
u_bq[17, 18, 25] += gnd     # PGND
u_bq[19, 20] += sw          # SW
u_bq[21] += btst            # BTST
u_bq[22] += regn            # REGN
u_bq[24] += vbus            # DSEL (Enable detection)

# BQ25895 Passives
l_sw = L_0805(value="2.2uH")
l_sw[1] += sw
l_sw[2] += bat

c_boot = C_0805(value="100nF")
c_boot[1] += btst
c_boot[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

c_dec_bq = C_0805(value="100nF")
c_dec_bq[1] += vbus
c_dec_bq[2] += gnd

# --- INA226 Power Monitor ---
u_ina = Part("test", "INA226", footprint="test:INA226")
u_ina[1] += gnd             # A1
u_ina[2] += gnd             # A0
u_ina[3] += sda             # SDA
u_ina[4] += scl             # SCL
u_ina[5] += vbus            # VS
u_ina[6] += gnd             # GND
u_ina[8] += vbus            # VIN+

# Shunt Resistor for INA226
r_shunt = R_0805(value="10m")
r_shunt[1] += u_ina[7]      # VIN-
r_shunt[2] += vbus          # Connects to BQ25895 VBUS input

c_dec_ina = C_0805(value="100nF")
c_dec_ina[1] += vbus
c_dec_ina[2] += gnd

# --- TPD4E05U06 ESD Protection ---
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[1] += d_plus          # D1+
u_esd[2] += d_minus         # D1-
u_esd[3, 8] += gnd          # GND
u_esd[4] += NC              # D2+
u_esd[5] += NC              # D2-
u_esd[6, 7, 9, 10] += NC    # NC

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
