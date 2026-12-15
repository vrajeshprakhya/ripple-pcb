from skidl import *

# Nets
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")
can_h = Net("CANH")
can_l = Net("CANL")
can_txd_in = Net("CAN_TXD")
can_rxd_out = Net("CAN_RXD")
chg_out = Net("CHG")
dsg_out = Net("DSG")
sda = Net("SDA")
scl = Net("SCL")

# Cell nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
# We use a generic net for the top cell to avoid role conflicts between 
# supply_vdd (BAT) and sense_plus (VC5)
cell5 = Net("CELL5")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V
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
afe[3] += cell0 # VSS
afe[17] += cell0 # VC0
afe[16] += cell1 # VC1
afe[15] += cell2 # VC2
afe[14] += cell3 # VC3
afe[13] += cell4 # VC4
afe[12] += cell5 # VC5
afe[10] += cell5 # BAT
afe[19] += cell5 # REGSRC
afe[18] += Net("VREG_AFE") # LDO output
afe[4] += sda
afe[5] += scl
afe[1] += Net("AFE_DSG_DRV")
afe[2] += Net("AFE_CHG_DRV")
afe[7] += NC # CAP1
afe[11] += NC # NC
afe[6] += NC # TS1
afe[20] += NC # ALERT
# Current sense
rsense = R_0805(value="10m")
afe[8] += rsense[1]
rsense[2] += afe[9]

# BQ76200 Driver
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += cell5 # BAT
drv[8] += cell0 # VSS
drv[11] += pack_plus # PACK
drv[6] += Net("AFE_DSG_DRV") # DSG_EN
drv[4] += Net("AFE_CHG_DRV") # CHG_EN
drv[5] += Net("AFE_CHG_DRV") # CP_EN
drv[12] += dsg_out # DSG Gate
drv[16] += chg_out # CHG Gate
drv[1] += NC # VDDCP
drv[3] += NC # NC
drv[13] += NC # NC
drv[15] += NC # NC
drv[7] += NC # PMON_EN
drv[9] += NC # PCHG_EN
drv[14] += NC # PCHG
drv[10] += NC # PACKDIV

# CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[1] += can_txd_in
can[4] += can_rxd_out
can[7] += can_h
can[6] += can_l
can[8] += gnd # High speed mode
can[5] += NC # VREF

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Decoupling
c_afe = C_0805(value="100nF")
c_afe[1] += cell5
c_afe[2] += cell0

c_drv = C_0805(value="100nF")
c_drv[1] += cell5
c_drv[2] += cell0

c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# Grounding
gnd += pack_minus
cell0 += pack_minus

ERC()
