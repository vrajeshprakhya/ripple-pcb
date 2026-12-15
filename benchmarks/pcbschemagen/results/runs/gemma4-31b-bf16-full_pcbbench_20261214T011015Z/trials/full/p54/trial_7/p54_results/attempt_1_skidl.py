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

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- BQ25895 Charger ---
u_bq = Part("test", "BQ25895", footprint="test:BQ25895")
u_bq[1] += vbus            # VBUS
u_bq[17, 18, 25] += gnd    # PGND
u_bq[13, 14] += bat        # BAT
u_bq[15, 16] += sys        # SYS
u_bq[19, 20] += sw         # SW
u_bq[5] += scl             # SCL
u_bq[6] += sda             # SDA
u_bq[2] += Net("D_PLUS")    # D+
u_bq[3] += Net("D_MINUS")   # D-
u_bq[9] += gnd             # ~CE (Enable)
u_bq[12] += gnd            # ~QON (Enable)
u_bq[22] += regn           # REGN
u_bq[21] += btst           # BTST
u_bq[24] += gnd            # DSEL (Disable detection for simplicity)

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
Net("BAT_FINAL") += r_shunt[2]

# INA226 Decoupling
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vbus
c_ina_dec[2] += gnd

# --- TPD4E05U06 ESD Protection ---
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u_esd[3, 8] += gnd
u_esd[1] += Net("D_PLUS")  # D1+
u_esd[2] += Net("D_MINUS") # D1-
# Pins 4, 5 are unused for this specific USB pair
u_esd[4] += NC
u_esd[5] += NC
u_esd[6, 7, 9, 10] += NC

# USB Input Connectors (Conceptual)
vbus_in = Net("VBUS_IN")
vbus_in += vbus
d_plus_in = Net("D_PLUS_IN")
d_plus_in += Net("D_PLUS")
d_minus_in = Net("D_MINUS_IN")
d_minus_in += Net("D_MINUS")

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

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
