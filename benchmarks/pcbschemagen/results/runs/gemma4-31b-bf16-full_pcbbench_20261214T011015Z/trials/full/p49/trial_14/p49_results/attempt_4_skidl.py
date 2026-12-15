from skidl import *

# Define Nets
# Battery Cells
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

# Power Rails
pack_plus = Net("PACK+")
gnd = Net("GND") 
vdd_3v3 = Net("VDD_3V3")

# Communication
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Control Signals
af_dsg_en = Net("AF_DSG_EN")
af_chg_en = Net("AF_CHG_EN")
i2c_sda = Net("SDA")
i2c_scl = Net("SCL")

# Output signals
chg_out = Net("CHG")
dsg_out = Net("DSG")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- BQ76920 AFE ---
u_afe = Part("test", "BQ76920", footprint="test:BQ76920")
u_afe[10] += pack_plus   # BAT (supply_vdd)
u_afe[19] += pack_plus   # REGSRC (supply_vdd)
u_afe[3] += gnd          # VSS (supply_gnd)
u_afe[18] += vdd_3v3     # REGOUT (out)
u_afe[17] += cell0       # VC0 (sense_minus)
u_afe[16] += cell1       # VC1 (sense_plus)
u_afe[15] += cell2       # VC2 (sense_plus)
u_afe[14] += cell3       # VC3 (sense_plus)
u_afe[13] += cell4       # VC4 (sense_plus)
u_afe[12] += cell5       # VC5 (sense_plus)
u_afe[4] += i2c_sda      # SDA
u_afe[5] += i2c_scl      # SCL
u_afe[1] += af_dsg_en    # DSG
u_afe[2] += af_chg_en    # CHG
u_afe[8] += Net("SRP")   # SRP
u_afe[9] += Net("SRN")   # SRN
u_afe[6] += NC           # TS1
u_afe[7] += NC           # CAP1
u_afe[11] += NC          # NC
u_afe[20] += NC          # ALERT

# AFE Decoupling
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += vdd_3v3
c_afe_dec[2] += gnd

# --- BQ76200 FET Driver ---
u_drv = Part("test", "BQ76200", footprint="test:BQ76200")
u_drv[2] += pack_plus    # BAT (supply_vdd)
u_drv[11] += pack_plus   # PACK (sense_plus)
u_drv[8] += gnd          # VSS (supply_gnd)
u_drv[6] += af_dsg_en    # DSG_EN
u_drv[4] += af_chg_en    # CHG_EN
u_drv[12] += dsg_out     # DSG
u_drv[16] += chg_out     # CHG
u_drv[5] += NC           # CP_EN
u_drv[7] += NC           # PMON_EN
u_drv[9] += NC           # PCHG_EN
u_drv[1] += NC           # VDDCP
u_drv[10] += NC          # PACKDIV
u_drv[14] += NC          # PCHG
u_drv[3, 13, 15] += NC   # NC

# Driver Decoupling
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += pack_plus
c_drv_dec[2] += gnd

# --- Power Supply (LDO) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += pack_plus    # INPUT
u_ldo[1] += gnd          # GND
u_ldo[2, 4] += vdd_3v3   # OUTPUT

# LDO Decoupling
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3      # VCC
u_can[2] += gnd          # GND
u_can[1] += can_txd      # D
u_can[4] += can_rxd      # R
u_can[7] += can_h        # CANH
u_can[6] += can_l        # CANL
u_can[8] += gnd          # RS
u_can[5] += NC           # VREF

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# --- I2C Pull-ups ---
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
i2c_sda += r_sda[2]
i2c_scl += r_scl[2]

ERC()
