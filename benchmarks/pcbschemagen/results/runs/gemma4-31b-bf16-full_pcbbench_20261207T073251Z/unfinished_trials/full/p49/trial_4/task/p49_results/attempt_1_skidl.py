from skidl import *

# --- Nets ---
# Power Rails
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND") # Common ground with PACK-

# Battery Cell Nodes
cell0 = Net("CELL0")
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5")

# Communication Nets
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Control Nets
af_chg_en = Net("AFE_CHG_EN")
af_dsg_en = Net("AFE_DSG_EN")
i2c_sda = Net("SDA")
i2c_scl = Net("SCL")

# Output Control
chg_out = Net("CHG")
dsg_out = Net("DSG")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply (LDO) ---
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus    # INPUT
ldo[1] += gnd          # ADJ/GND
ldo[2, 4] += vdd_3v3   # OUTPUT_1, OUTPUT_2

# Decoupling for LDO
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += pack_plus
c_ldo_in[2] += gnd

c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# --- AFE (BQ76920) ---
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus   # BAT
afe[19] += pack_plus   # REGSRC
afe[3] += gnd          # VSS

# Cell connections
afe[17] += cell0        # VC0
afe[16] += cell1        # VC1
afe[15] += cell2        # VC2
afe[14] += cell3        # VC3
afe[13] += cell4        # VC4
afe[12] += cell5        # VC5

# I2C and Control
afe[4] += i2c_sda      # SDA
afe[5] += i2c_scl      # SCL
afe[2] += af_chg_en    # CHG
afe[1] += af_dsg_en    # DSG

# Unused/Other
afe[6] += NC           # TS1
afe[7] += NC           # CAP1 (Simplified for schematic)
afe[8] += NC           # SRP
afe[9] += NC           # SRN
afe[11] += NC          # NC
afe[18] += NC          # REGOUT (Using external LDO)
afe[20] += NC          # ALERT

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
i2c_sda += r_sda[2]
i2c_scl += r_scl[2]

# --- FET Driver (BQ76200) ---
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus    # BAT
drv[8] += gnd          # VSS
drv[11] += pack_plus   # PACK

# Control Inputs from AFE
drv[4] += af_chg_en    # CHG_EN
drv[6] += af_dsg_en    # DSG_EN
drv[5] += NC           # CP_EN
drv[7] += NC           # PMON_EN
drv[9] += NC           # PCHG_EN

# Driver Outputs
drv[16] += chg_out     # CHG
drv[12] += dsg_out     # DSG
drv[14] += NC          # PCHG

# Unused
drv[1] += NC           # VDDCP
drv[3] += NC           # NC
drv[10] += NC          # PACKDIV
drv[13] += NC          # NC
drv[15] += NC          # NC

# --- CAN Transceiver (SN65HVD230) ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3      # VCC
can[2] += gnd          # GND
can[8] += gnd          # RS (High speed)
can[1] += can_txd      # D
can[4] += can_rxd      # R
can[7] += can_h        # CANH
can[6] += can_l        # CANL
can[5] += NC           # VREF

# Decoupling for CAN
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# Ground unification
gnd += pack_minus

ERC()
