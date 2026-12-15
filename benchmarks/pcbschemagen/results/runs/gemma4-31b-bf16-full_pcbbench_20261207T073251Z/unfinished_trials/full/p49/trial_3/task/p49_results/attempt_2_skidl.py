from skidl import *

# Nets
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND") # System ground = PACK-

# Input/Output Nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
chg_out = Net("CHG")
dsg_out = Net("DSG")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO for 3.3V
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_pos
ldo[1] += gnd
ldo[2, 4] += vdd_3v3
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_pos
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_pos # BAT
afe[19] += pack_pos # REGSRC
afe[3] += gnd       # VSS
afe[17] += cell0    # VC0
afe[16] += cell1    # VC1
afe[15] += cell2    # VC2
afe[14] += cell3    # VC3
afe[13] += cell4    # VC4
afe[12] += cell5    # VC5
afe[11] += NC       # NC
afe[7] += NC        # CAP1
afe[6] += NC        # TS1
afe[8] += pack_pos   # SRP
afe[9] += pack_pos   # SRN
afe[20] += NC       # ALERT

# AFE Decoupling
c_afe = C_0805(value="100nF")
c_afe[1] += pack_pos
c_afe[2] += gnd

# I2C Bus
sda = Net("SDA")
scl = Net("SCL")
afe[4] += sda
afe[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# BQ76200 Driver
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_pos # BAT
drv[8] += gnd      # VSS
drv[3] += NC       # NC
drv[13] += NC      # NC
drv[15] += NC      # NC
drv[11] += pack_pos # PACK
drv[10] += NC      # PACKDIV
drv[7] += NC       # PMON_EN
drv[5] += NC       # CP_EN
drv[9] += NC       # PCHG_EN

# Charge Pump Capacitor (Critical for BQ76200)
c_cp = C_0805(value="1uF")
c_cp[1] += drv[1] # VDDCP
c_cp[2] += pack_pos

# Connect AFE to Driver
afe[2] += drv[4]    # CHG -> CHG_EN
afe[1] += drv[6]    # DSG -> DSG_EN

# Driver Outputs to External Nets
drv[16] += chg_out  # CHG
drv[12] += dsg_out  # DSG
drv[14] += NC       # PCHG

# Driver Decoupling
c_drv = C_0805(value="100nF")
c_drv[1] += pack_pos
c_drv[2] += gnd

# SN65HVD230 CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3   # VCC
can[2] += gnd       # GND
can[1] += can_txd    # D
can[4] += can_rxd    # R
can[7] += can_h      # CANH
can[6] += can_l      # CANL
can[8] += gnd       # RS (High speed)
can[5] += NC        # VREF

# CAN Decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# Map input/output nodes to internal nets
cell0 += pack_neg
cell5 += pack_pos

ERC()
