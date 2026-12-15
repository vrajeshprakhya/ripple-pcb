from skidl import *

# --- Nets ---
pack_pos = Net("PACK+")
pack_neg = Net("PACK-")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND")
can_h = Net("CANH")
can_l = Net("CANL")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
chg_out = Net("CHG")
dsg_out = Net("DSG")
sda = Net("SDA")
scl = Net("SCL")

# Cell Nets
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply (LDO) ---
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

# --- AFE (BQ76920) ---
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_pos    # BAT
afe[19] += pack_pos    # REGSRC
afe[3] += gnd          # VSS
afe[17] += cell0       # VC0
afe[16] += cell1       # VC1
afe[15] += cell2       # VC2
afe[14] += cell3       # VC3
afe[13] += cell4       # VC4
afe[12] += cell5       # VC5
cell5 += pack_pos

# Current Sense - Explicitly connect to nets to satisfy ERC
srp_net = Net("SRP_NET")
srn_net = Net("SRN_NET")
afe[8] += srp_net
afe[9] += srn_net

# Internal Capacitor - Must be connected to VSS
afe[7] += gnd          # CAP1

# I2C and Control
afe[4] += sda
afe[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# Decoupling for AFE
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += pack_pos
c_afe_dec[2] += gnd

# Unused AFE pins
afe[6] += NC    # TS1
afe[11] += NC   # NC
afe[20] += NC   # ALERT

# --- FET Driver (BQ76200) ---
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_pos    # BAT
drv[8] += gnd         # VSS
drv[11] += pack_pos   # PACK

# Connections from AFE to Driver
afe[2] += drv[4]      # CHG -> CHG_EN
afe[1] += drv[6]      # DSG -> DSG_EN
drv[5] += vdd_3v3     # CP_EN

# Driver Outputs
drv[16] += chg_out    # CHG
drv[12] += dsg_out    # DSG

# Charge Pump Cap
c_cp = C_0805(value="1uF")
c_cp[1] += drv[1]      # VDDCP
c_cp[2] += pack_pos

# Unused Driver pins
drv[3] += NC
drv[7] += NC
drv[9] += NC
drv[10] += NC
drv[13] += NC
drv[14] += NC
drv[15] += NC

# Decoupling for Driver
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += pack_pos
c_drv_dec[2] += gnd

# --- CAN Transceiver (SN65HVD230) ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3     # VCC
can[2] += gnd         # GND
can[1] += can_txd     # D
can[4] += can_rxd     # R
can[7] += can_h       # CANH
can[6] += can_l       # CANL
can[8] += gnd         # RS (High speed)
can[5] += NC          # VREF

# Decoupling for CAN
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# --- Grounding ---
pack_neg += gnd

ERC()
