from skidl import *

# Nets
vbus = Net("VBUS")
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sys_load = Net("SYS_LOAD")
sda = Net("SDA")
scl = Net("SCL")
d_plus = Net("D+")
d_minus = Net("D-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# BQ25895 Charger
u_bq = Part("test", "BQ25895", footprint="test:BQ25895")
u_bq[1] += vbus            # VBUS
u_bq[17, 18, 25] += gnd    # PGND
u_bq[13, 14] += bat        # BAT
u_bq[15, 16] += sys        # SYS
u_bq[23] += sys            # PMID (Connected to SYS to avoid floating)
u_bq[5] += scl             # SCL
u_bq[6] += sda             # SDA
u_bq[2] += d_plus          # D+
u_bq[3] += d_minus         # D-
u_bq[9] += gnd             # ~CE (Enable)
u_bq[12] += gnd            # ~QON (Battery FET Enable)
u_bq[4] += NC              # STAT (Unused, mark NC)
u_bq[7] += NC              # ~INT (Unused, mark NC)
u_bq[8] += NC              # OTG (Unused, mark NC)
u_bq[24] += NC             # DSEL (Unused, mark NC)

# BQ25895 Passives
l_sw = L_0805(value="2.2uH")
u_bq[19, 20] += l_sw[1]
l_sw[2] += sys

c_bst = C_0805(value="100nF")
c_bst[1] += u_bq[21]        # BTST
c_bst[2] += u_bq[19]        # SW

c_regn = C_0805(value="1uF")
c_regn[1] += u_bq[22]       # REGN
c_regn[2] += gnd

r_ilim = R_0805(value="10k")
u_bq[10] += r_ilim[1]
r_ilim[2] += gnd

r_ts = R_0805(value="10k")
u_bq[11] += r_ts[1]
r_ts[2] += gnd

# INA226 Power Monitor
u_ina = Part("test", "INA226", footprint="test:INA226")
u_ina[5] += vbus           # VS
u_ina[6] += gnd            # GND
u_ina[1, 2] += gnd         # A0, A1
u_ina[3] += sda            # SDA
u_ina[4] += scl            # SCL
u_ina[8] += sys            # VIN+ (Supply side)

r_shunt = R_0805(value="10m") # Shunt resistor
sys += r_shunt[1]
r_shunt[2] += sys_load
u_ina[7] += sys_load       # VIN- (Load side)

# TPD4E05U06 ESD Protection
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[3, 8] += gnd
u_esd[1] += d_plus         # D1+
u_esd[2] += d_minus        # D1-
u_esd[4] += NC             # D2+
u_esd[5] += NC             # D2-
u_esd[6, 7, 9, 10] += NC

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Decoupling and Bulk Caps
c_in = C_0805(value="10uF")
c_in[1] += vbus
c_in[2] += gnd

c_out = C_0805(value="10uF")
c_out[1] += sys
c_out[2] += gnd

c_dec_bq = C_0805(value="100nF")
c_dec_bq[1] += vbus
c_dec_bq[2] += gnd

c_dec_ina = C_0805(value="100nF")
c_dec_ina[1] += vbus
c_dec_ina[2] += gnd

ERC()
