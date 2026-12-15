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
chg_sig = Net("CHG_SIG")
dsg_sig = Net("DSG_SIG")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus
ldo[1] += gnd
ldo[2] += vdd_3v3
ldo[4] += vdd_3v3
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus  # BAT
afe[19] += pack_plus  # REGSRC
afe[3] += cell0       # VSS
afe[17] += cell0      # VC0
afe[16] += cell1      # VC1
afe[15] += cell2      # VC2
afe[14] += cell3      # VC3
afe[13] += cell4      # VC4
afe[12] += cell5      # VC5
afe[1] += dsg_sig     # DSG driver output
afe[2] += chg_sig     # CHG driver output
afe[11] += NC         # NC
afe[6] += NC          # TS1
afe[20] += NC         # ALERT

# Decoupling for BQ76920 CAP1
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += cell0

# I2C lines (SDA/SCL)
sda = Net("SDA")
scl = Net("SCL")
afe[4] += sda
afe[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1]
vdd_3v3 += r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# BQ76200 FET Driver
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus   # BAT
drv[8] += cell0       # VSS
drv[11] += pack_plus  # PACK
drv[4] += chg_sig     # CHG_EN
drv[6] += dsg_sig     # DSG_EN
drv[5] += dsg_sig     # CP_EN
drv[7] += NC          # PMON_EN
drv[9] += NC          # PCHG_EN
drv[10] += NC         # PACKDIV
drv[3] += NC          # NC
drv[13] += NC         # NC
drv[15] += NC         # NC

# Driver Outputs
drv_chg_gate = Net("DRV_CHG_GATE")
drv_dsg_gate = Net("DRV_DSG_GATE")
drv[16] += drv_chg_gate
drv[12] += drv_dsg_gate
drv[14] += NC         # PCHG

# Charge pump capacitor
c_vddcp = C_0805(value="100nF")
drv[1] += c_vddcp[1]
c_vddcp[2] += pack_plus

# MOSFETs
q_chg = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_dsg = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# Charge FET
q_chg[4] += drv_chg_gate
q_chg[5] += pack_plus
q_chg[6] += pack_plus
q_chg[7] += pack_plus
q_chg[8] += pack_plus
q_chg[9] += pack_plus
q_chg[1] += Net("FET_MID_RAIL")
q_chg[2] += Net("FET_MID_RAIL")
q_chg[3] += Net("FET_MID_RAIL")

# Discharge FET
q_dsg[4] += drv_dsg_gate
q_dsg[5] += Net("FET_MID_RAIL")
q_dsg[6] += Net("FET_MID_RAIL")
q_dsg[7] += Net("FET_MID_RAIL")
q_dsg[8] += Net("FET_MID_RAIL")
q_dsg[9] += Net("FET_MID_RAIL")
q_dsg[1] += pack_minus
q_dsg[2] += pack_minus
q_dsg[3] += pack_minus

# CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[1] += can_txd
can[4] += can_rxd
can[6] += can_l
can[7] += can_h
can[8] += gnd         # RS to GND for high speed
can[5] += NC          # VREF
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# Output node mapping
chg_out_node = Net("CHG")
dsg_out_node = Net("DSG")
chg_out_node += drv_chg_gate
dsg_out_node += drv_dsg_gate

# Grounding
cell0 += gnd
pack_minus += gnd

ERC()
