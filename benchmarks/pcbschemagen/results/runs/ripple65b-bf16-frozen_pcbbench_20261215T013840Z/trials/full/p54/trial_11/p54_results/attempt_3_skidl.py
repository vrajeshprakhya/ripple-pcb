from skidl import *

# ============================================================
# Nets
# ============================================================
vbus = Net("VBUS")
dp   = Net("D+")
dm   = Net("D-")
gnd  = Net("GND")
bat  = Net("BAT")
sys  = Net("SYS")
sw   = Net("SW")
btst = Net("BTST")
ts   = Net("TS")
scl  = Net("SCL")
sda  = Net("SDA")

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# TPD4E05U06 - USB ESD protection
# ============================================================
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd[1]  += dp          # D1+ -> USB D+
esd[2]  += dm          # D1- -> USB D-
esd[3]  += gnd         # GND
esd[4]  += NC          # D2+ unused
esd[5]  += NC          # D2- unused
esd[6]  += NC          # NC
esd[7]  += NC          # NC
esd[8]  += gnd         # GND
esd[9]  += NC          # NC
esd[10] += NC          # NC

# ============================================================
# BQ25895 - Li-ion charger / power path
# ============================================================
bq = Part("test", "BQ25895", footprint="test:BQ25895")
bq[1]  += vbus         # VBUS input (5V)
bq[2]  += dp           # D+
bq[3]  += dm           # D-
bq[4]  += NC           # STAT (unused)
bq[5]  += scl          # I2C SCL
bq[6]  += sda          # I2C SDA
bq[7]  += NC           # INT (unused)
bq[8]  += gnd          # OTG - tie low (boost disabled)
bq[9]  += gnd          # CE - active low, tie low to enable charge
bq[10] += gnd          # ILIM - tie low for max charge current
bq[11] += ts           # TS - dedicated net (no NTC)
bq[12] += gnd          # QON - active low, tie low to enable BATFET
bq[13] += bat          # BAT
bq[14] += bat          # BAT
bq[15] += sys          # SYS output
bq[16] += sys          # SYS output
bq[17] += gnd          # PGND
bq[18] += gnd          # PGND
bq[19] += sw           # SW
bq[20] += sw           # SW
bq[21] += btst         # BTST - bootstrap cap to SW (separate net)
bq[22] += gnd          # REGN - internal LDO output
bq[23] += gnd          # PMID - power path output
bq[24] += gnd          # DSEL - pull low for D+/D- detection
bq[25] += gnd          # PGND exposed pad

# ============================================================
# INA226 - I2C power monitor (battery voltage sensing)
# ============================================================
ina = Part("test", "INA226", footprint="test:INA226")
ina[1] += gnd          # A1 -> GND (address 0x40)
ina[2] += gnd          # A0 -> GND (address 0x40)
ina[3] += sda          # I2C SDA
ina[4] += scl          # I2C SCL
ina[5] += vbus         # VS (5V supply)
ina[6] += gnd          # GND
ina[7] += gnd          # VIN- -> GND (battery negative)
ina[8] += bat          # VIN+ -> BAT (battery positive)

# ============================================================
# Shunt resistor for INA226 (between sense_plus and sense_minus)
# ============================================================
r_shunt = R_0805(value="1")
r_shunt[1] += bat      # BAT side
r_shunt[2] += ina[8]   # INA226 VIN+ (sense_plus)

# ============================================================
# Decoupling capacitors (100nF on every IC supply)
# ============================================================
c1 = C_0805(value="100nF")   # BQ25895 VBUS decoupling
c1[1] += vbus
c1[2] += gnd

c2 = C_0805(value="100nF")   # BQ25895 REGN decoupling
c2[1] += bq[22]
c2[2] += gnd

c3 = C_0805(value="100nF")   # BQ25895 PMID decoupling
c3[1] += bq[23]
c3[2] += gnd

c4 = C_0805(value="100nF")   # BQ25895 bootstrap (SW <-> BTST)
c4[1] += sw
c4[2] += btst

c5 = C_0805(value="100nF")   # INA226 VS decoupling
c5[1] += vbus
c5[2] += gnd

# ============================================================
# I2C pull-ups (4.7k)
# ============================================================
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda  += r_sda[2]
scl  += r_scl[2]

ERC()
