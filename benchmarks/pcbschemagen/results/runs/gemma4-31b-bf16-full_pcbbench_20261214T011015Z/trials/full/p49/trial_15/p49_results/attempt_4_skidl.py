from skidl import *

# --- Nets ---
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
sense_plus = Net("SENSE_PLUS")
sense_neg = Net("SENSE_NEG")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")

# Battery Cells
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

# Communication
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Control/Output
chg_out = Net("CHG")
dsg_out = Net("DSG")
sda = Net("SDA")
scl = Net("SCL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- LDO Regulator ---
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus
ldo[1] += gnd
ldo[2, 4] += vdd_3v3
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# --- BQ76920 AFE ---
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus   # BAT (supply_vdd)
afe[19] += pack_plus   # REGSRC (supply_vdd)
afe[3] += pack_minus   # VSS (supply_gnd)
afe[18] += vdd_3v3     # REGOUT

# Cell Sensing
afe[17] += cell0       # VC0
afe[16] += cell1       # VC1
afe[15] += cell2       # VC2
afe[14] += cell3       # VC3
afe[13] += cell4       # VC4
afe[12] += cell5       # VC5

# Current Sensing - Use dedicated sense nets to avoid role conflict with supply_vdd
afe[8] += sense_plus   # SRP (sense_plus)
afe[9] += sense_neg    # SRN (sense_minus)

# Bridge PACK+ to SENSE_PLUS via 0R resistor to separate roles
r_bridge = R_0805(value="0")
r_bridge[1] += pack_plus
r_bridge[2] += sense_plus

# Shunt resistor for current measurement
r_shunt = R_0805(value="10m")
r_shunt[1] += sense_plus
r_shunt[2] += sense_neg

afe[4] += sda          # SDA
afe[5] += scl          # SCL
afe[7] += NC           # CAP1
afe[6] += NC           # TS1
afe[11] += NC          # NC
afe[20] += NC          # ALERT

# Decoupling for AFE
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += vdd_3v3
c_afe_dec[2] += pack_minus

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# --- BQ76200 Driver ---
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus    # BAT (supply_vdd)
drv[8] += pack_minus   # VSS (supply_gnd)
drv[11] += sense_plus  # PACK (sense_plus)
drv[4] += afe[2]       # CHG_EN <- AFE CHG
drv[6] += afe[1]       # DSG_EN <- AFE DSG
drv[5] += vdd_3v3      # CP_EN
drv[7] += vdd_3v3      # PMON_EN
drv[9] += NC           # PCHG_EN
drv[16] += chg_out     # CHG
drv[12] += dsg_out     # DSG
drv[14] += NC          # PCHG
drv[10] += NC          # PACKDIV
drv[3, 13, 15] += NC   # NC

# Charge Pump Cap
c_cp = C_0805(value="1uF")
c_cp[1] += drv[1]      # VDDCP
c_cp[2] += pack_plus

# Decoupling for Driver
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += pack_plus
c_drv_dec[2] += pack_minus

# --- SN65HVD230 CAN Transceiver ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3      # VCC
can[2] += gnd          # GND
can[1] += can_txd      # D (TXD)
can[4] += can_rxd      # R (RXD)
can[7] += can_h        # CANH
can[6] += can_l        # CANL
can[8] += gnd          # RS (High speed)
can[5] += NC           # VREF

# Decoupling for CAN
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# Connect system grounds
pack_minus += gnd

ERC()
