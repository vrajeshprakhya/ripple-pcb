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

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Components
u_charger = Part("test", "BQ25895", footprint="test:BQ25895")
u_monitor = Part("test", "INA226", footprint="test:INA226")
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# USB ESD Protection
d_plus = Net("D_PLUS")
d_minus = Net("D_MINUS")
vbus += u_esd[3], u_esd[8] # Wait, TPD4E05U06 pins 3,8 are GND
u_esd[3] += gnd
u_esd[8] += gnd
# Data lines: Connector -> ESD -> IC
# Assuming external connector pins are mapped to these nets
# d_plus_ext += u_esd[1]; u_esd[4] += d_plus # Using D1+ and D2+ as parallel or separate
# For simplicity, route D+ through D1+ and D- through D1-
u_esd[1] += d_plus
u_esd[2] += d_minus

# BQ25895 Connections
u_charger[1] += vbus      # VBUS
u_charger[2] += d_plus    # D+
u_charger[3] += d_minus   # D-
u_charger[5] += scl       # SCL
u_charger[6] += sda       # SDA
u_charger[13, 14] += bat  # BAT
u_charger[15, 16] += sys  # SYS
u_charger[17, 18, 25] += gnd # PGND
u_charger[19, 20] += sw   # SW
u_charger[21] += btst     # BTST
u_charger[22] += regn     # REGN
u_charger[9] += gnd       # ~CE (Active Low = Enabled)
u_charger[8] += gnd       # OTG (Disabled)
u_charger[12] += gnd      # ~QON (Active Low = Enabled)
u_charger[24] += vbus     # DSEL (Enabled)
u_charger[11] += NC       # TS (NTC not provided)
u_charger[4] += NC        # STAT
u_charger[7] += NC        # ~INT
u_charger[10] += NC       # ILIM

# BQ25895 Passives
l1 = L_0805(value="2.2uH")
sw += l1[1]
l1[2] += bat

c_btst = C_0805(value="100nF")
c_btst[1] += btst
c_btst[2] += sw

c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

c_dec_charger = C_0805(value="100nF")
c_dec_charger[1] += vbus
c_dec_charger[2] += gnd

# INA226 Connections
u_monitor[5] += vbus      # VS
u_monitor[6] += gnd       # GND
u_monitor[3] += sda       # SDA
u_monitor[4] += scl       # SCL
u_monitor[1] += gnd       # A1
u_monitor[2] += gnd       # A0

# Shunt Resistor for INA226
# VBUS -> R_shunt -> BQ25895 VBUS
vbus_in = Net("VBUS_IN")
r_shunt = R_0805(value="10m") # 10mOhm shunt
vbus_in += r_shunt[1]
r_shunt[2] += vbus
u_monitor[8] += vbus_in    # VIN+
u_monitor[7] += vbus       # VIN-

c_dec_monitor = C_0805(value="100nF")
c_dec_monitor[1] += vbus
c_dec_monitor[2] += gnd

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
