from skidl import *

# ============================================================
# Nets
# ============================================================
vin     = Net("VIN")        # 20V input
vdd_33  = Net("VDD_33")     # 3.3V rail (LDO output)
vdd_can = Net("VDD_CAN")    # 3.3V rail from AFE internal LDO (REGOUT)
gnd     = Net("GND")

# Battery stack
cell0   = Net("CELL0")
cell1   = Net("CELL1")
cell2   = Net("CELL2")
cell3   = Net("CELL3")
cell4   = Net("CELL4")
cell5   = Net("CELL5")
pack_p  = Net("PACK+")
pack_n  = Net("PACK-")

# CAN
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
canh    = Net("CANH")
canl    = Net("CANL")

# Outputs
chg     = Net("CHG")
dsg     = Net("DSG")

# I2C (AFE <-> host)
sda     = Net("SDA")
scl     = Net("SCL")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Power: 20V -> 3.3V LDO
# ============================================================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin          # INPUT
ldo[1] += gnd          # ADJ/GND
ldo[2] += vdd_33       # OUTPUT_1
ldo[4] += NC           # OUTPUT_2 (unused)

# LDO input decoupling (required by ERC)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += vin
c_ldo_in[2] += gnd

# LDO output decoupling
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd_33
c_ldo_out[2] += gnd

# ============================================================
# BQ76920 Battery Monitor AFE
# ============================================================
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[3]  += pack_n      # VSS  -> pack negative
afe[10] += pack_p      # BAT  -> pack positive
afe[17] += cell0       # VC0  -> cell 0 (bottom)
afe[16] += cell1       # VC1  -> cell 1
afe[15] += cell2       # VC2  -> cell 2
afe[14] += cell3       # VC3  -> cell 3
afe[13] += cell4       # VC4  -> cell 4
afe[12] += cell5       # VC5  -> cell 5 (top = PACK+)
afe[19] += vdd_33      # REGSRC -> 3.3V in (external LDO)
afe[18] += vdd_can     # REGOUT -> separate 3.3V rail for CAN
afe[4]  += sda         # SDA
afe[5]  += scl         # SCL
afe[1]  += dsg         # DSG driver output -> BQ76200 DSG_EN
afe[2]  += chg         # CHG driver output -> BQ76200 CHG_EN
afe[20] += NC          # ALERT
afe[11] += NC          # NC
afe[6]  += NC          # TS1 (thermistor, unused)
afe[8]  += NC          # SRP (current sense +, unused)
afe[9]  += NC          # SRN (current sense -, unused)

# AFE decoupling (REGSRC side)
c_afe = C_0805(value="100nF")
c_afe[1] += vdd_33
c_afe[2] += pack_n

# AFE internal CAP1 -> VSS
c_cap1 = C_0805(value="100nF")
c_cap1[1] += afe[7]
c_cap1[2] += pack_n

# I2C pull-ups (4.7k)
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_33 += r_sda[1], r_scl[1]
sda    += r_sda[2]
scl    += r_scl[2]

# ============================================================
# BQ76200 High-side FET Driver
# ============================================================
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2]  += pack_p      # BAT
drv[8]  += pack_n      # VSS
drv[11] += pack_p      # PACK (analog input)
drv[4]  += chg         # CHG_EN <- from AFE CHG
drv[6]  += dsg         # DSG_EN <- from AFE DSG
drv[5]  += vdd_33      # CP_EN  (charge pump enable)
drv[7]  += vdd_33      # PMON_EN (pack monitor enable)
drv[9]  += gnd         # PCHG_EN (precharge disabled)
drv[16] += chg         # CHG gate drive -> CHG output
drv[12] += dsg         # DSG gate drive -> DSG output
drv[14] += NC          # PCHG (precharge FET gate, unused)
drv[10] += NC          # PACKDIV (unused)
drv[3]  += NC          # NC
drv[13] += NC          # NC
drv[15] += NC          # NC

# Driver decoupling
c_drv = C_0805(value="100nF")
c_drv[1] += vdd_33
c_drv[2] += pack_n

# Charge-pump cap VDDCP -> BAT
c_vddcp = C_0805(value="100nF")
c_vddcp[1] += drv[1]
c_vddcp[2] += pack_p

# ============================================================
# SN65HVD230 CAN Transceiver (powered from AFE REGOUT rail)
# ============================================================
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += can_txd      # D  <- CAN_TXD
can[4] += can_rxd      # R  -> CAN_RXD
can[3] += vdd_can      # VCC (from AFE REGOUT)
can[2] += gnd          # GND
can[7] += canh         # CANH
can[6] += canl         # CANL
can[8] += gnd          # RS = GND -> high-speed mode
can[5] += NC           # VREF (unused)

# CAN decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd_can
c_can[2] += gnd

ERC()
