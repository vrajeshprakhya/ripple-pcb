from skidl import *

# Define Nets
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
chg_out = Net("CHG")
dsg_out = Net("DSG")
sda = Net("SDA")
scl = Net("SCL")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus
ldo[1] += gnd
ldo[2, 4] += vdd_3v3
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus # BAT (supply_vdd)
afe[19] += pack_plus # REGSRC (supply_vdd)
afe[3] += gnd        # VSS (supply_gnd)
afe[17] += cell0     # VC0 (sense_minus)
afe[16] += cell1     # VC1 (sense_plus)
afe[15] += cell2     # VC2 (sense_plus)
afe[14] += cell3     # VC3 (sense_plus)
afe[13] += cell4     # VC4 (sense_plus)
afe[12] += cell5     # VC5 (sense_plus)
afe[4] += sda
afe[5] += scl
afe[1] += Net("AFE_DSG")
afe[2] += Net("AFE_CHG")
afe[11] += NC
afe[6] += NC # TS1
afe[7] += NC # CAP1
afe[8] += Net("SRP")
afe[9] += Net("SRN")
afe[18] += NC # REGOUT
afe[20] += NC # ALERT
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += pack_plus
c_afe_dec[2] += gnd

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# BQ76200 Driver
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus # BAT (supply_vdd)
drv[8] += gnd       # VSS (supply_gnd)
drv[4] += Net("AFE_CHG")
drv[6] += Net("AFE_DSG")
drv[5] += Net("AFE_CHG") # CP_EN
drv[7] += NC # PMON_EN
drv[9] += NC # PCHG_EN
drv[11] += pack_plus # PACK (sense_plus)
drv[16] += chg_out
drv[12] += dsg_out
drv[14] += NC # PCHG
drv[1] += NC # VDDCP
drv[3, 13, 15] += NC
drv[10] += NC # PACKDIV
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += pack_plus
c_drv_dec[2] += gnd

# SN65HVD230 CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[1] += can_txd
can[4] += can_rxd
can[7] += can_h
can[6] += can_l
can[8] += gnd # High speed mode
can[5] += NC # VREF
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# Grounding and Input Mapping
cell0 += gnd
pack_minus += gnd

ERC()
