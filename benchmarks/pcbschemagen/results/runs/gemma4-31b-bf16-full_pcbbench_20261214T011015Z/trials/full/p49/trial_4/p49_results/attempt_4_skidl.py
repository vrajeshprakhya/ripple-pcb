from skidl import *

# Nets
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")
vdd_3v3 = Net("VDD_3V3")
afe_regout = Net("AFE_REGOUT")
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
C_0805(value="10uF")[1] += pack_plus
C_0805(value="10uF")[2] += gnd
C_0805(value="10uF")[1] += vdd_3v3
C_0805(value="10uF")[2] += gnd

# BQ76920 AFE - Explicitly connect all pins 1-20
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[1] += Net("AFE_DSG_DRV") # DSG
afe[2] += Net("AFE_CHG_DRV") # CHG
afe[3] += cell0              # VSS
afe[4] += sda                # SDA
afe[5] += scl                # SCL
afe[6] += NC                 # TS1
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]          # CAP1
c_cap1[2] += cell0
afe[8] += pack_plus          # SRP
afe[9] += pack_plus          # SRN
afe[10] += pack_plus         # BAT
afe[11] += NC                # NC
afe[12] += cell5             # VC5
afe[13] += cell4             # VC4
afe[14] += cell3             # VC3
afe[15] += cell2             # VC2
afe[16] += cell1             # VC1
afe[17] += cell0             # VC0
afe[18] += afe_regout        # REGOUT
afe[19] += pack_plus         # REGSRC
afe[20] += NC                # ALERT

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# BQ76200 Driver - Explicitly connect all pins 1-16
drv = Part("test", "BQ76200", footprint="test:BQ76200")
c_vddcp = C_0805(value="100nF")
drv[1] += c_vddcp[1]         # VDDCP
c_vddcp[2] += pack_plus
drv[2] += pack_plus          # BAT
drv[3] += NC                 # NC
drv[4] += afe[2]             # CHG_EN
drv[5] += afe[2]             # CP_EN
drv[6] += afe[1]             # DSG_EN
drv[7] += pack_plus          # PMON_EN
drv[8] += cell0              # VSS
drv[9] += NC                 # PCHG_EN
drv[10] += NC                # PACKDIV
drv[11] += pack_plus         # PACK
drv[12] += dsg_out           # DSG
drv[13] += NC                # NC
drv[14] += NC                # PCHG
drv[15] += NC                # NC
drv[16] += chg_out           # CHG

# Driver Decoupling
C_0805(value="100nF")[1] += pack_plus
C_0805(value="100nF")[2] += cell0

# CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += can_txd            # D
can[2] += gnd                # GND
can[3] += vdd_3v3            # VCC
can[4] += can_rxd            # R
can[5] += NC                 # VREF
can[6] += can_l              # CANL
can[7] += can_h              # CANH
can[8] += gnd                # RS
C_0805(value="100nF")[1] += vdd_3v3
C_0805(value="100nF")[2] += gnd

# Grounding
cell0 += gnd
pack_minus += gnd

ERC()
