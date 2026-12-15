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
chg_out_net = Net("CHG")
dsg_out_net = Net("DSG")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")

# Ground tie
pack_minus += gnd

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Supply: LDO 3.3V
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus  # INPUT
ldo[1] += gnd         # GND
ldo[2, 4] += vdd_3v3  # OUTPUT
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# AFE: BQ76920
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus  # BAT
afe[19] += pack_plus  # REGSRC
afe[3] += gnd         # VSS
afe[17] += cell0      # VC0
afe[16] += cell1      # VC1
afe[15] += cell2      # VC2
afe[14] += cell3      # VC3
afe[13] += cell4      # VC4
afe[12] += cell5      # VC5
afe[8] += pack_plus   # SRP
afe[9] += pack_minus  # SRN
afe[11] += NC         # NC
afe[6] += NC          # TS1
afe[20] += NC         # ALERT

# Decoupling for AFE LDO
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += afe[18] # REGOUT
c_afe_dec[2] += gnd

# Internal Cap for BQ76920
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += gnd

# I2C Pull-ups
sda = Net("SDA")
scl = Net("SCL")
afe[4] += sda
afe[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# FET Driver: BQ76200
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus   # BAT
drv[8] += gnd         # VSS
drv[11] += pack_plus  # PACK
drv[4] += afe[2]      # CHG_EN <- AFE CHG
drv[6] += afe[1]      # DSG_EN <- AFE DSG
drv[5] += vdd_3v3     # CP_EN
drv[7] += NC          # PMON_EN
drv[9] += NC          # PCHG_EN
drv[10] += NC         # PACKDIV
drv[14] += NC         # PCHG
drv[3, 13, 15] += NC   # NC

# Charge Pump Cap
c_cp = C_0805(value="1uF")
drv[1] += c_cp[1]     # VDDCP
c_cp[2] += pack_plus

# MOSFETs
q_chg = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_dsg = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# Charge FET: High Side
drv[16] += q_chg[4]   # CHG gate
q_chg[5,6,7,8,9] += pack_plus # Drain to Pack+
q_chg[1,2,3] += chg_out_net   # Source to Discharge FET Drain

# Discharge FET: High Side
drv[12] += q_dsg[4]   # DSG gate
q_dsg[5,6,7,8,9] += chg_out_net # Drain to Charge FET Source
q_dsg[1,2,3] += dsg_out_net     # Source to Output

# CAN Transceiver: SN65HVD230
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3     # VCC
can[2] += gnd         # GND
can[8] += gnd         # RS (High speed)
can[1] += can_txd_in  # D (TXD)
can[4] += can_rxd_out # R (RXD)
can[7] += can_h       # CANH
can[6] += can_l       # CANL
can[5] += NC          # VREF

# Decoupling for CAN
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# Decoupling for Driver
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += drv[2] # BAT
c_drv_dec[2] += gnd

ERC()
