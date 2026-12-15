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

can_txd_in = Net("CAN_TXD")
can_rxd_out = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

chg_out = Net("CHG")
dsg_out = Net("DSG")

vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus   # INPUT (supply_vdd)
ldo[1] += gnd         # ADJ/GND (supply_gnd)
ldo[2, 4] += vdd_3v3  # OUTPUT

# LDO Decoupling
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus  # BAT (supply_vdd)
afe[19] += pack_plus  # REGSRC (supply_vdd)
afe[3] += gnd         # VSS (supply_gnd)
afe[17] += cell0      # VC0 (sense_minus)
afe[16] += cell1      # VC1
afe[15] += cell2      # VC2
afe[14] += cell3      # VC3
afe[13] += cell4      # VC4
afe[12] += cell5      # VC5
afe[8] += pack_plus   # SRP (sense_plus)
afe[9] += gnd         # SRN (sense_minus)
afe[11] += NC         # NC
afe[6] += NC          # TS1
afe[7] += gnd         # CAP1
afe[20] += NC         # ALERT

# AFE Decoupling
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += pack_plus
c_afe_dec[2] += gnd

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

# BQ76200 FET Driver
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus   # BAT (supply_vdd)
drv[8] += gnd         # VSS (supply_gnd)
drv[4] += afe[2]      # CHG_EN
drv[6] += afe[1]      # DSG_EN
drv[5] += afe[18]     # CP_EN
drv[7] += afe[18]     # PMON_EN
drv[9] += gnd         # PCHG_EN
drv[11] += pack_plus  # PACK (sense_plus)
drv[3, 13, 15] += NC  # NC pins
drv[10] += NC         # PACKDIV

# Driver Outputs
drv[16] += chg_out    # CHG
drv[12] += dsg_out    # DSG
drv[14] += NC         # PCHG

# Driver Decoupling
c_drv_cp = C_0805(value="1uF")
c_drv_cp[1] += drv[1]  # VDDCP
c_drv_cp[2] += pack_plus

# SN65HVD230 CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3     # VCC (supply_vdd)
can[2] += gnd         # GND (supply_gnd)
can[1] += can_txd_in  # D
can[4] += can_rxd_out # R
can[6] += can_l       # CANL
can[7] += can_h       # CANH
can[8] += gnd         # RS
can[5] += NC          # VREF

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# Grounding
pack_minus += gnd
cell0 += gnd

ERC()
