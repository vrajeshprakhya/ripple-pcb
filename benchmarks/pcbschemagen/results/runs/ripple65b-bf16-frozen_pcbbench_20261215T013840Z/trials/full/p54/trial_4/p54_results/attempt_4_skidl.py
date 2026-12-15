from skidl import *

# ==================== INTERFACE NODES ====================
vbus    = Net("VBUS")
dplus   = Net("D+")
dminus  = Net("D-")
gnd     = Net("GND")
bat     = Net("BAT")
sys_out = Net("SYS")

# ==================== INTERNAL NODES ====================
vdd33   = Net("VDD33")
sda     = Net("SDA")
scl     = Net("SCL")
sw      = Net("SW")
btst    = Net("BTST")
regn    = Net("REGN")

# ==================== TEMPLATES ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== USB ESD PROTECTION ====================
# TPD4E05U06: channels D1+/D1- protect USB 2.0 data lines
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1]  += dplus     # D1+ -> protected USB D+
esd1[2]  += dminus    # D1- -> protected USB D-
esd1[3]  += gnd       # GND
esd1[4]  += NC        # D2+ unused
esd1[5]  += NC        # D2- unused
esd1[6]  += NC        # NC
esd1[7]  += NC        # NC
esd1[8]  += gnd       # GND
esd1[9]  += NC        # NC
esd1[10] += NC        # NC

# ==================== 3.3V LDO FOR INA226 ====================
# TLV1117-33: 5V VBUS -> 3.3V for INA226
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[1] += gnd         # ADJ/GND
ldo[2] += vdd33       # OUTPUT_1 -> 3.3V
ldo[3] += vbus        # INPUT
ldo[4] += NC          # OUTPUT_2 unused

# LDO input decoupling
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += vbus
c_ldo_in[2] += gnd

# LDO output decoupling + bulk
c_ldo_out = C_0805(value="1uF")
c_ldo_out[1] += vdd33
c_ldo_out[2] += gnd

# ==================== BQ25895 CHARGE CONTROLLER ====================
bq = Part("test", "BQ25895", footprint="test:BQ25895")
bq[1]  += vbus        # VBUS (5V input)
bq[2]  += dplus       # D+ (USB detection)
bq[3]  += dminus      # D- (USB detection)
bq[4]  += NC          # STAT (open-drain status, unused)
bq[5]  += scl         # SCL (I2C)
bq[6]  += sda         # SDA (I2C)
bq[7]  += NC          # INT (interrupt, unused)
bq[8]  += NC          # OTG (boost mode enable, unused)
bq[9]  += NC          # CE (active low, floating = enabled)
bq[10] += NC          # ILIM (input current limit, unused)
bq[11] += NC          # TS (NTC thermistor, unused)
bq[12] += NC          # QON (BATFET control, unused)
bq[13] += bat         # BAT
bq[14] += bat         # BAT
bq[15] += sys_out     # SYS output
bq[16] += sys_out     # SYS output
bq[17] += gnd         # PGND
bq[18] += gnd         # PGND
bq[19] += sw          # SW switching node
bq[20] += sw          # SW switching node
bq[21] += btst        # BTST (bootstrap)
bq[22] += regn        # REGN (internal LDO output)
bq[23] += bat         # PMID (power path output -> BAT)
bq[24] += NC          # DSEL (D+/D- detection enable, unused)
bq[25] += gnd         # PGND (exposed pad)

# Buck inductor: SW -> GND
l1 = L_0805(value="4.7uH")
l1[1] += sw
l1[2] += gnd

# Bootstrap capacitor: BTST -> SW
c_btst = C_0805(value="100nF")
c_btst[1] += btst
c_btst[2] += sw

# REGN bypass capacitor (required 1uF)
c_regn = C_0805(value="1uF")
c_regn[1] += regn
c_regn[2] += gnd

# BQ25895 supply decoupling (100nF between VBUS and PGND)
c_bq = C_0805(value="100nF")
c_bq[1] += vbus
c_bq[2] += gnd

# Battery output decoupling
c_bat = C_0805(value="100nF")
c_bat[1] += bat
c_bat[2] += gnd

# SYS output bulk capacitor
c_sys = C_0805(value="10uF")
c_sys[1] += sys_out
c_sys[2] += gnd

# ==================== INA226 POWER MONITOR ====================
ina = Part("test", "INA226", footprint="test:INA226")
ina[1] += gnd         # A1 -> GND (address bit)
ina[2] += gnd         # A0 -> GND (address bit, addr = 0x40)
ina[3] += sda         # SDA (I2C data)
ina[4] += scl         # SCL (I2C clock)
ina[5] += vdd33       # VS (3.3V supply)
ina[6] += gnd         # GND
ina[7] += gnd         # VIN- (load side of shunt -> GND)
ina[8] += bat         # VIN+ (supply side of shunt -> BAT)

# INA226 supply decoupling (100nF between VS and GND)
c_ina = C_0805(value="100nF")
c_ina[1] += vdd33
c_ina[2] += gnd

# ==================== I2C PULL-UPS ====================
# 4.7k pull-ups on SDA and SCL (shared bus for BQ25895 + INA226)
r_sda = R_0805(value="4.7k")
r_sda[1] += vdd33
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vdd33
r_scl[2] += scl

# ==================== ERC ====================
ERC()
