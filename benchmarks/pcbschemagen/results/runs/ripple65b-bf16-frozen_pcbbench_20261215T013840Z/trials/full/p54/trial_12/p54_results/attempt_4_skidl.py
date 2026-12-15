from skidl import *

# ==================== Nets ====================
vbus    = Net("VBUS")
dp      = Net("D+")
dm      = Net("D-")
gnd     = Net("GND")
bat     = Net("BAT")
sys_net = Net("SYS")
sw      = Net("SW")
scl     = Net("SCL")
sda     = Net("SDA")

# ==================== Passive Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== USB ESD Protection ====================
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd[1]  += dp        # D1+ -> D+
esd[2]  += dm        # D1- -> D-
esd[3]  += gnd       # GND
esd[4]  += NC        # D2+ unused
esd[5]  += NC        # D2- unused
esd[6]  += NC        # NC
esd[7]  += NC        # NC
esd[8]  += gnd       # GND
esd[9]  += NC        # NC
esd[10] += NC        # NC

# ==================== BQ25895 Charger ====================
bq = Part("test", "BQ25895", footprint="test:BQ25895")
bq[1]  += vbus       # VBUS (5V input)
bq[2]  += dp         # D+ (charger detection)
bq[3]  += dm         # D- (charger detection)
bq[4]  += NC         # STAT (open)
bq[5]  += scl        # SCL (I2C)
bq[6]  += sda        # SDA (I2C)
bq[7]  += NC         # INT (open)
bq[8]  += gnd        # OTG (boost disabled)
bq[9]  += gnd        # CE (active low -> charge ENABLED)
bq[10] += NC         # ILIM (default)
bq[11] += NC         # TS (no NTC)
bq[12] += gnd        # QON (active low -> BATFET ENABLED)
bq[13] += bat        # BAT
bq[14] += bat        # BAT
bq[15] += sys_net    # SYS
bq[16] += sys_net    # SYS
bq[17] += gnd        # PGND
bq[18] += gnd        # PGND
bq[19] += sw         # SW
bq[20] += sw         # SW
bq[21] += NC         # BTST (bootstrap cap connected below)
bq[22] += NC         # REGN (bypass cap connected below)
bq[23] += NC         # PMID
bq[24] += gnd        # DSEL (detection enabled)
bq[25] += gnd        # PGND exposed pad

# Bootstrap capacitor: BTST -> SW
cbtst = C_0805(value="100nF")
cbtst[1] += bq[21]
cbtst[2] += sw

# REGN bypass capacitor
cregn = C_0805(value="1uF")
cregn[1] += bq[22]
cregn[2] += gnd

# Buck inductor: SW -> BAT
l1 = L_0805(value="1uH")
l1[1] += sw
l1[2] += bat

# ==================== BQ25895 Decoupling ====================
cbq1 = C_0805(value="100nF")
cbq1[1] += vbus
cbq1[2] += gnd

cbq2 = C_0805(value="100nF")
cbq2[1] += vbus
cbq2[2] += gnd

# ==================== INA226 Power Monitor ====================
ina = Part("test", "INA226", footprint="test:INA226")
ina[1] += gnd        # A1 (GND)
ina[2] += gnd        # A0 (GND)
ina[3] += sda        # SDA (I2C)
ina[4] += scl        # SCL (I2C)
ina[5] += vbus       # VS (5V supply)
ina[6] += gnd        # GND
ina[7] += gnd        # VIN- (load side)
ina[8] += bat        # VIN+ (battery rail)

# INA226 decoupling
cina = C_0805(value="100nF")
cina[1] += vbus
cina[2] += gnd

# ==================== I2C Pull-ups ====================
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus += r_sda[1]
vbus += r_scl[1]
sda  += r_sda[2]
scl  += r_scl[2]

ERC()
