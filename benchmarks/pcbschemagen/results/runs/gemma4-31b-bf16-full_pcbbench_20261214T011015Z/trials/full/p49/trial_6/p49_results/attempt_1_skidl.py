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

can_txd_in = Net("CAN_TXD")
can_rxd_out = Net("CAN_RXD")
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

# LDO Decoupling
c_in = C_0805(value="10uF")
c_in[1] += pack_plus
c_in[2] += gnd

c_out = C_0805(value="10uF")
c_out[1] += vdd_3v3
c_out[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus  # BAT
afe[3] += gnd         # VSS
afe[19] += pack_plus  # REGSRC
afe[18] += vdd_3v3    # REGOUT (assuming 3.3V config)

# Cell Connections
afe[17] += cell0
afe[16] += cell1
afe[15] += cell2
afe[14] += cell3
afe[13] += cell4
afe[12] += cell5

# AFE I2C
afe[4] += sda
afe[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# AFE Other pins
afe[8] += pack_plus # SRP (simplified sense)
afe[9] += pack_plus # SRN (simplified sense)
afe[7] += NC        # CAP1
afe[6] += NC        # TS1
afe[11] += NC       # NC
afe[20] += NC       # ALERT

# BQ76200 Driver
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus # BAT
drv[8] += gnd       # VSS
drv[11] += pack_plus # PACK

# Connect AFE to Driver
afe[2] += drv[4]    # CHG -> CHG_EN
afe[1] += drv[6]    # DSG -> DSG_EN
drv[5] += vdd_3v3   # CP_EN
drv[7] += vdd_3v3   # PMON_EN
drv[9] += gnd       # PCHG_EN

# Driver Outputs
drv[16] += chg_out  # CHG
drv[12] += dsg_out  # DSG
drv[14] += NC       # PCHG
drv[1] += NC        # VDDCP
drv[3, 13, 15] += NC
drv[10] += NC       # PACKDIV

# CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[1] += can_txd_in
can[4] += can_rxd_out
can[6] += can_l
can[7] += can_h
can[8] += gnd       # RS (High speed)
can[5] += NC        # VREF

# Decoupling for ICs
c_afe = C_0805(value="100nF")
c_afe[1] += vdd_3v3
c_afe[2] += gnd

c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# Grounding
gnd += pack_minus

ERC()
