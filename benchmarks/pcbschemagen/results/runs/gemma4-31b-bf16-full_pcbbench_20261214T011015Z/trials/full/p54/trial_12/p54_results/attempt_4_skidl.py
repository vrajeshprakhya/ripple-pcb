from skidl import *

# Nets
vbus_in = Net("VBUS_IN")
vbus_sense = Net("VBUS_SENSE")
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

# Components
u_charger = Part("test", "BQ25895", footprint="test:BQ25895")
u_monitor = Part("test", "INA226", footprint="test:INA226")
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# USB ESD Protection
u_esd[1] += d_plus    # D1+
u_esd[2] += d_minus   # D1-
u_esd[3] += gnd       # GND
u_esd[4] += NC        # D2+
u_esd[5] += NC        # D2-
u_esd[6] += NC        # NC
u_esd[7] += NC        # NC
u_esd[8] += gnd       # GND
u_esd[9] += NC        # NC
u_esd[10] += NC       # NC

# BQ25895 Connections
u_charger[1] += vbus_sense    # VBUS (supply_vdd)
u_charger[2] += d_plus        # D+
u_charger[3] += d_minus       # D-
u_charger[5] += scl           # SCL
u_charger[6] += sda           # SDA
u_charger[13, 14] += bat      # BAT
u_charger[15, 16] += sys      # SYS
u_charger[17, 18, 25] += gnd  # PGND
u_charger[19, 20] += sw       # SW
u_charger[21] += btst         # BTST
u_charger[22] += regn         # REGN
u_charger[23] += sys          # PMID
u_charger[9] += gnd           # ~CE
u_charger[8] += gnd           # OTG
u_charger[12] += gnd          # ~QON
u_charger[24] += vbus_sense   # DSEL
u_charger[11] += NC           # TS
u_charger[4] += NC            # STAT
u_charger[7] += NC            # ~INT
u_charger[10] += NC           # ILIM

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
c_dec_charger[1] += vbus_sense
c_dec_charger[2] += gnd

# INA226 Connections
u_monitor[5] += vbus_sense    # VS (supply_vdd)
u_monitor[6] += gnd           # GND
u_monitor[3] += sda           # SDA
u_monitor[4] += scl           # SCL
u_monitor[1] += gnd           # A1
u_monitor[2] += gnd           # A0

# Shunt Resistor and Sense Connections
# To avoid role conflict, we ensure the sense pins connect to the nets
# but we must be careful with how SKiDL assigns roles.
r_shunt = R_0805(value="10m")
vbus_in += r_shunt[1]
r_shunt[2] += vbus_sense

u_monitor[8] += vbus_in       # VIN+ (sense_plus)
u_monitor[7] += vbus_sense    # VIN- (sense_minus)

c_dec_monitor = C_0805(value="100nF")
c_dec_monitor[1] += vbus_sense
c_dec_monitor[2] += gnd

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus_sense += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

ERC()
