from skidl import *

# Define Nets
vbus = Net("VBUS")
gnd = Net("GND")
bat = Net("BAT")
sys = Net("SYS")
sda = Net("SDA")
scl = Net("SCL")
usb_dp = Net("D+")
usb_dn = Net("D-")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- TPD4E05U06 ESD Protection ---
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
usb_dp += esd1[1] # D1+
usb_dn += esd1[2] # D1-
esd1[3] += gnd
esd1[4] += NC
esd1[5] += NC
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd
esd1[9] += NC
esd1[10] += NC

# --- BQ25895 Charger ---
u_charger = Part("test", "BQ25895", footprint="test:BQ25895")
u_charger[1] += vbus      # VBUS
u_charger[2] += usb_dp    # D+
u_charger[3] += usb_dn    # D-
u_charger[4] += NC        # STAT
u_charger[5] += scl       # SCL
u_charger[6] += sda       # SDA
u_charger[7] += NC        # INT
u_charger[8] += NC        # OTG
u_charger[9] += gnd       # ~CE
u_charger[10] += NC       # ILIM
u_charger[11] += NC       # TS
u_charger[12] += gnd      # ~QON
u_charger[13, 14] += Net("BAT_INTERNAL")
u_charger[15, 16] += sys  # SYS
u_charger[17, 18, 25] += gnd # PGND
u_charger[19, 20] += Net("SW_NODE") # SW
u_charger[21] += Net("BTST_NODE") # BTST
u_charger[22] += Net("REGN_NODE") # REGN
u_charger[23] += NC       # PMID
u_charger[24] += NC       # DSEL

# BQ25895 Passives
l_sw = L_0805(value="2.2uH")
l_sw[1] += Net("SW_NODE")
l_sw[2] += Net("BAT_INTERNAL")

c_bst = C_0805(value="100nF")
c_bst[1] += Net("BTST_NODE")
c_bst[2] += Net("SW_NODE")

c_regn = C_0805(value="1uF")
c_regn[1] += Net("REGN_NODE")
c_regn[2] += gnd

c_dec_bq = C_0805(value="100nF")
c_dec_bq[1] += vbus
c_dec_bq[2] += gnd

# --- INA226 Power Monitor ---
u_monitor = Part("test", "INA226", footprint="test:INA226")
u_monitor[1] += gnd       # A1
u_monitor[2] += gnd       # A0
u_monitor[3] += sda       # SDA
u_monitor[4] += scl       # SCL
u_monitor[5] += vbus      # VS
u_monitor[6] += gnd       # GND
u_monitor[8] += Net("BAT_INTERNAL") # VIN+ (Sense Plus)
u_monitor[7] += Net("SENSE_MINUS")  # VIN- (Sense Minus)

# Shunt Resistor: Must be between VIN+ and VIN-
# Connection: BAT_INTERNAL -> VIN+ -> VIN- -> Shunt -> BAT
r_shunt = R_0805(value="10m")
r_shunt[1] += Net("SENSE_MINUS")
r_shunt[2] += bat

# INA226 Decoupling
c_dec_ina = C_0805(value="100nF")
c_dec_ina[1] += vbus
c_dec_ina[2] += gnd

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
