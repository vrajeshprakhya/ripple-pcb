from skidl import *

# Nets
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND") # System ground (PACK-)
gnd += pack_minus

# I2C Nets
sda = Net("SDA")
scl = Net("SCL")

# CAN Nets
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Battery Cell Nets
cell0 = Net("CELL0") # Same as pack_minus
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # Same as pack_plus
cell0 += pack_minus
cell5 += pack_plus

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
afe[10] += pack_plus # BAT
afe[19] += pack_plus # REGSRC
afe[3] += gnd        # VSS
afe[17] += cell0     # VC0
afe[16] += cell1     # VC1
afe[15] += cell2     # VC2
afe[14] += cell3     # VC3
afe[13] += cell4     # VC4
afe[12] += cell5     # VC5
afe[4] += sda        # SDA
afe[5] += scl        # SCL
afe[11] += NC        # NC
afe[7] += NC        # CAP1 (simplified)
afe[6] += NC        # TS1
afe[8] += pack_plus  # SRP (simplified current sense)
afe[9] += pack_plus  # SRN (simplified current sense)
afe[20] += NC        # ALERT

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# BQ76200 FET Driver
driver = Part("test", "BQ76200", footprint="test:BQ76200")
driver[2] += pack_plus # BAT
driver[8] += gnd       # VSS
driver[4] += afe[2]    # CHG_EN connected to AFE CHG output
driver[6] += afe[1]    # DSG_EN connected to AFE DSG output
driver[5] += afe[1]    # CP_EN (simplified: enable pump with DSG)
driver[7] += NC        # PMON_EN
driver[9] += NC        # PCHG_EN
driver[3, 13, 15] += NC
driver[11] += pack_plus # PACK
driver[10] += NC        # PACKDIV

# Output nodes for FETs
chg_out = Net("CHG")
dsg_out = Net("DSG")
driver[16] += chg_out
driver[12] += dsg_out

# Charge Pump Cap
c_cp = C_0805(value="100nF")
c_cp[1] += driver[1] # VDDCP
c_cp[2] += pack_plus

# SN65HVD230 CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[1] += can_txd
can[4] += can_rxd
can[6] += can_l
can[7] += can_h
can[8] += gnd # RS to GND for high speed
can[5] += NC  # VREF

# Decoupling Caps
c_afe = C_0805(value="100nF")
c_afe[1] += pack_plus
c_afe[2] += gnd

c_driver = C_0805(value="100nF")
c_driver[1] += pack_plus
c_driver[2] += gnd

c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

ERC()
