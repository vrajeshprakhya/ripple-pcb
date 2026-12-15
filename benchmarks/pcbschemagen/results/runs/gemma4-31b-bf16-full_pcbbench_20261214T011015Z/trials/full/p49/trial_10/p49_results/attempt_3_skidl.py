from skidl import *

# Define Nets
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
sense_resistor_net = Net("SENSE_RES") # Separates supply rail from sense pins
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
pack_div = Net("PACKDIV_OUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Current Sense Resistor (Physical separation of PACK+ and SENSE_RES)
rsense = R_0805(value="10m")
pack_plus += rsense[1]
rsense[2] += sense_resistor_net

# LDO Regulator
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += sense_resistor_net
ldo[1] += gnd
ldo[2, 4] += vdd_3v3

# LDO Decoupling
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += sense_resistor_net
cin_ldo[2] += gnd
cout_ldo = C_0805(value="10uF")
cout_ldo[1] += vdd_3v3
cout_ldo[2] += gnd

# BQ76920 AFE
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus # BAT
afe[19] += pack_plus # REGSRC
afe[3] += gnd        # VSS
afe[17] += cell0
afe[16] += cell1
afe[15] += cell2
afe[14] += cell3
afe[13] += cell4
afe[12] += cell5
afe[11] += NC
afe[6] += NC # TS1
afe[8] += pack_plus # SRP (Sense Plus)
afe[9] += sense_resistor_net # SRN (Sense Minus)
afe[20] += NC # ALERT

# AFE CAP1
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += gnd

# AFE Decoupling
cafe = C_0805(value="100nF")
cafe[1] += afe[18] # REGOUT
cafe[2] += gnd

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]
afe[4] += sda
afe[5] += scl

# BQ76200 FET Driver
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus # BAT
drv[8] += gnd       # VSS
drv[11] += sense_resistor_net # PACK
drv[3, 13, 15] += NC
drv[5] += vdd_3v3 # CP_EN
drv[7] += vdd_3v3 # PMON_EN
drv[9] += NC # PCHG_EN
drv[14] += NC # PCHG
drv[10] += pack_div

# Connect AFE to Driver
afe[1] += drv[6] # DSG -> DSG_EN
afe[2] += drv[4] # CHG -> CHG_EN

# Driver Outputs
drv[12] += dsg_out
drv[16] += chg_out

# VDDCP Capacitor
c_vddcp = C_0805(value="1uF")
c_vddcp[1] += drv[1]
c_vddcp[2] += pack_plus

# Driver Decoupling
cdrv = C_0805(value="100nF")
cdrv[1] += pack_plus
cdrv[2] += gnd

# SN65HVD230 CAN Transceiver
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[8] += gnd # RS
can[1] += can_txd
can[4] += can_rxd
can[7] += can_h
can[6] += can_l
can[5] += NC # VREF

# CAN Decoupling
ccan = C_0805(value="100nF")
ccan[1] += vdd_3v3
ccan[2] += gnd

# Battery Stack Grounding
cell0 += pack_minus
gnd += pack_minus

ERC()
