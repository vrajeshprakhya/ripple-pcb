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

# ==================== USB ESD Protection ====================
# TPD4E05U06: 4-channel ESD protection for USB D+/D-
tpd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tpd[1]  += dp     # D1+ -> D+
tpd[2]  += dm     # D1- -> D-
tpd[3]  += gnd    # GND
tpd[4]  += NC     # D2+ unused
tpd[5]  += NC     # D2- unused
tpd[6]  += NC     # NC
tpd[7]  += NC     # NC
tpd[8]  += gnd    # GND
tpd[9]  += NC     # NC
tpd[10] += NC     # NC

# ==================== BQ25895 Charger ====================
bq = Part("test", "BQ25895", footprint="test:BQ25895")
bq[1]  += vbus    # VBUS input (5V)
bq[2]  += dp      # D+ (charger detection)
bq[3]  += dm      # D- (charger detection)
bq[4]  += NC      # STAT (open)
bq[5]  += scl     # SCL (I2C)
bq[6]  += sda     # SDA (I2C)
bq[7]  += NC      # INT (open)
bq[8]  += gnd     # OTG (boost disabled)
bq[9]  += gnd     # CE (active low -> charge enabled)
bq[10] += NC      # ILIM (default)
bq[11] += NC      # TS (no NTC)
bq[12] += gnd     # QON (active low -> BATFET enabled)
bq[13] += bat     # BAT
bq[14] += bat     # BAT
bq[15] += sys_net # SYS
bq[16] += sys_net # SYS
bq[17] += gnd     # PGND
bq[18] += gnd     # PGND
bq[19] += sw      # SW
bq[20] += sw      # SW
bq[21] += boot    # BTST (bootstrap)
bq[22] += regn    # REGN (internal LDO output)
bq[23] += NC      # PMID (open)
bq[24] += gnd     # DSEL (detection enabled)
bq[25] += gnd     # PGND (exposed pad)

# ==================== INA226 Power Monitor ====================
ina = Part("test", "INA226", footprint="test:INA226")
ina[1] += gnd     # A1 -> GND (address)
ina[2] += gnd     # A0 -> GND (address)
ina[3] += sda     # SDA (I2C)
ina[4] += scl     # SCL (I2C)
ina[5] += vbus    # VS (power supply 5V)
ina[6] += gnd     # GND
ina[7] += gnd     # VIN- (load side of shunt)
ina[8] += bat     # VIN+ (supply side of shunt / battery voltage)

# ==================== Passives ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# I2C pull-ups (4.7k to VBUS)
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vbus  += r_sda[1]
sda   += r_sda[2]
vbus  += r_scl[1]
scl   += r_scl[2]

# Buck inductor: SW -> BAT (1uH)
l1 = Part("test", "L", value="1u", footprint="test:L_0805")
sw  += l1[1]
bat += l1[2]

# Bootstrap capacitor: BTST -> SW (100nF)
c_boot = C_0805(value="100nF")
boot  += c_boot[1]
sw    += c_boot[2]

# REGN bypass: REGN -> GND (1uF)
c_regn = C_0805(value="1uF")
regn  += c_regn[1]
gnd   += c_regn[2]

# Decoupling: BQ25895 VBUS -> GND (100nF x2)
c_bq1 = C_0805(value="100nF")
vbus += c_bq1[1]
gnd  += c_bq1[2]

c_bq2 = C_0805(value="100nF")
vbus += c_bq2[1]
gnd  += c_bq2[2]

# Decoupling: INA226 VS -> GND (100nF)
c_ina = C_0805(value="100nF")
vbus += c_ina[1]
gnd  += c_ina[2]

# Battery output decoupling: BAT -> GND (100nF)
c_bat = C_0805(value="100nF")
bat += c_bat[1]
gnd += c_bat[2]

ERC()
