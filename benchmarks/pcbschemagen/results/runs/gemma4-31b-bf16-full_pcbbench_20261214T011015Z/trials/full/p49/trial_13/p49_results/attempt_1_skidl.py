from skidl import *

# Define Nets
cell0 = Net("CELL0") # Battery Negative / VSS
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # Battery Positive / PACK+
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
chg_out = Net("CHG")
dsg_out = Net("DSG")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")
sda = Net("SDA")
scl = Net("SCL")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V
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
afe[10] += pack_plus # BAT
afe[19] += pack_plus # REGSRC
afe[17] += cell0 # VC0
afe[16] += cell1 # VC1
afe[15] += cell2 # VC2
afe[14] += cell3 # VC3
afe[13] += cell4 # VC4
afe[12] += cell5 # VC5
afe[4] += sda
afe[5] += scl
afe[1] += Net("AFE_DSG_DRV")
afe[2] += Net("AFE_CHG_DRV")
afe[11] += NC
afe[6] += NC # TS1
afe[7] += C_0805(value="100nF")[1] # CAP1
C_0805(value="100nF")[2] += cell0 # CAP1 to VSS
# Decoupling for AFE (REGSRC to VSS)
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += pack_plus
c_afe_dec[2] += cell0

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# BQ76200 FET Driver
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[8] += cell0 # VSS
drv[2] += pack_plus # BAT
drv[11] += pack_plus # PACK
drv[6] += Net("AFE_DSG_DRV") # DSG_EN
drv[4] += Net("AFE_CHG_DRV") # CHG_EN
drv[5] += Net("AFE_CHG_DRV") # CP_EN (Simplified: tied to CHG)
drv[7] += pack_plus # PMON_EN (Enable)
drv[9] += NC # PCHG_EN
drv[12] += dsg_out # DSG Gate Drive
drv[16] += chg_out # CHG Gate Drive
drv[10] += NC # PACKDIV
drv[1] += C_0805(value="1uF")[1] # VDDCP
C_0805(value="1uF")[2] += pack_plus
drv[3, 13, 15] += NC
# Decoupling for Driver
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += pack_plus
c_drv_dec[2] += cell0

# MOSFETs (High Side)
# Discharge FET
q_dsg = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_dsg[4] += dsg_out # Gate
q_dsg[1, 2, 3] += pack_minus # Source
q_dsg[5, 6, 7, 8, 9] += pack_plus # Drain (Assuming High Side config)
# Note: In a real BMS, Drain/Source orientation depends on if it's high-side or low-side.
# For high-side N-FET, Source is towards load (pack_minus) and Drain towards pack_plus.

# Charge FET
q_chg = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_chg[4] += chg_out # Gate
q_chg[1, 2, 3] += pack_minus # Source
q_chg[5, 6, 7, 8, 9] += pack_plus # Drain

# CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3 # VCC
can[2] += gnd # GND
can[1] += can_txd # D
can[4] += can_rxd # R
can[6] += can_l # CANL
can[7] += can_h # CANH
can[8] += gnd # RS (High speed)
can[5] += NC # VREF
# Decoupling for CAN
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# Current Sense connections (simplified)
afe[8] += Net("SRP")
afe[9] += Net("SRN")

ERC()
