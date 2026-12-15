from skidl import *

# ===================== Nets =====================
vbus     = Net("VBUS")
dp       = Net("D+")
dm       = Net("D-")
gnd      = Net("GND")
bat      = Net("BAT")       # Battery positive terminal (output)
bat_chg  = Net("BAT_CHG")   # Node after shunt, feeds charger
sys      = Net("SYS")
sda      = Net("SDA")
scl      = Net("SCL")
sw       = Net("SW")
pmid     = Net("PMID")
btst     = Net("BTST")
regn     = Net("REGN")

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ===================== TPD4E05U06 ESD protection =====================
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd[1]  += dp
esd[2]  += dm
esd[3]  += gnd
esd[4]  += NC   # D2+ unused
esd[5]  += NC   # D2- unused
esd[6]  += NC
esd[7]  += NC
esd[8]  += gnd
esd[9]  += NC
esd[10] += NC

# ===================== BQ25895 charger =====================
bq = Part("test", "BQ25895", footprint="test:BQ25895")
bq[1]  += vbus      # VBUS
bq[2]  += dp        # D+
bq[3]  += dm        # D-
bq[4]  += NC        # STAT
bq[5]  += scl       # SCL
bq[6]  += sda       # SDA
bq[7]  += NC        # INT
bq[8]  += NC        # OTG
bq[9]  += NC        # CE
bq[10] += NC        # ILIM
bq[11] += NC        # TS
bq[12] += NC        # QON
bq[13] += bat_chg   # BAT
bq[14] += bat_chg   # BAT
bq[15] += sys       # SYS
bq[16] += sys       # SYS
bq[17] += gnd       # PGND
bq[18] += gnd       # PGND
bq[19] += sw        # SW
bq[20] += sw        # SW
bq[21] += btst      # BTST
bq[22] += regn      # REGN
bq[23] += pmid      # PMID
bq[24] += NC        # DSEL
bq[25] += gnd       # PGND exposed pad

# ===================== Current shunt (INA226) =====================
r_shunt = R_0805(value="1m")
bat     += r_shunt[1]
r_shunt[2] += bat_chg

# ===================== Switching inductor SW -> PMID =====================
l1 = L_0805(value="4.7uH")
l1[1] += sw
l1[2] += pmid

# ===================== Bootstrap capacitor =====================
c_btst = C_0805(value="100nF")
c_btst[1] += sw
c_btst[2] += btst

# ===================== REGN bypass =====================
c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

# ===================== BQ25895 decoupling =====================
c_bq1 = C_0805(value="100nF")
c_bq1[1] += vbus
c_bq1[2] += gnd
c_bq2 = C_0805(value="100nF")
c_bq2[1] += vbus
c_bq2[2] += gnd
c_bq3 = C_0805(value="10uF")
c_bq3[1] += vbus
c_bq3[2] += gnd

# ===================== INA226 power monitor =====================
ina = Part("test", "INA226", footprint="test:INA226")
ina[1] += gnd       # A1 = GND (address 0x40)
ina[2] += gnd       # A0 = GND
ina[3] += sda       # SDA
ina[4] += scl       # SCL
ina[5] += vbus      # VS
ina[6] += gnd       # GND
ina[7] += bat_chg   # VIN- (load side of shunt)
ina[8] += bat       # VIN+ (supply side of shunt)

# INA226 decoupling
c_ina = C_0805(value="100nF")
c_ina[1] += vbus
c_ina[2] += gnd

# ===================== I2C pull-ups =====================
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1], r_scl[1]
sda  += r_sda[2]
scl  += r_scl[2]

ERC()
