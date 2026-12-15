from skidl import *

# --- Nets ---
# Power Rails
pack_plus = Net("PACK+")
pack_minus = Net("PACK-")
vdd_3v3 = Net("VDD_3V3")
gnd = Net("GND") # System ground, tied to pack_minus

# Battery Cell Taps
cell0 = Net("CELL0") # VSS
cell1 = Net("CELL1")
cell2 = Net("CELL2")
cell3 = Net("CELL3")
cell4 = Net("CELL4")
cell5 = Net("CELL5") # BAT

# Communication
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# Control Signals
afe_chg_out = Net("AFE_CHG")
afe_dsg_out = Net("AFE_DSG")
i2c_sda = Net("SDA")
i2c_scl = Net("SCL")

# Output Terminals
chg_out = Net("CHG")
dsg_out = Net("DSG")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply ---
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += pack_plus
ldo[1] += gnd
ldo[2, 4] += vdd_3v3

# LDO Decoupling
c_in = C_0805(value="10uF")
c_in[1] += pack_plus
c_in[2] += gnd

c_out = C_0805(value="10uF")
c_out[1] += vdd_3v3
c_out[2] += gnd

# --- AFE: BQ76920 ---
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += cell5     # BAT
afe[19] += cell5     # REGSRC
afe[3] += cell0      # VSS
afe[17] += cell0     # VC0
afe[16] += cell1     # VC1
afe[15] += cell2     # VC2
afe[14] += cell3     # VC3
afe[13] += cell4     # VC4
afe[12] += cell5     # VC5
afe[2] += afe_chg_out
afe[1] += afe_dsg_out
afe[4] += i2c_sda
afe[5] += i2c_scl
afe[7] += NC         # CAP1 (Usually a cap to VSS, but marked NC if not specified)
afe[6] += NC         # TS1
afe[8] += pack_plus  # SRP (Current sense)
afe[9] += pack_plus  # SRN (Current sense - simplified for schematic)
afe[11] += NC        # NC
afe[18] += NC        # REGOUT (Using external 3.3V)
afe[20] += NC        # ALERT

# AFE Decoupling (100nF between VDD/BAT and VSS)
c_afe_dec = C_0805(value="100nF")
c_afe_dec[1] += cell5
c_afe_dec[2] += cell0

# I2C Pull-ups
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
i2c_sda += r_sda[2]
i2c_scl += r_scl[2]

# --- FET Driver: BQ76200 ---
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += cell5      # BAT
drv[8] += cell0      # VSS
drv[4] += afe_chg_out # CHG_EN
drv[6] += afe_dsg_out # DSG_EN
drv[16] += chg_out   # CHG Gate Drive
drv[12] += dsg_out   # DSG Gate Drive
drv[5] += NC         # CP_EN
drv[7] += NC         # PMON_EN
drv[9] += NC         # PCHG_EN
drv[10] += NC        # PACKDIV
drv[11] += pack_plus # PACK
drv[1] += NC         # VDDCP (Cap usually goes here to BAT)
drv[3, 13, 15] += NC  # NC

# Driver Decoupling
c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += cell5
c_drv_dec[2] += cell0

# --- CAN Transceiver: SN65HVD230 ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3    # VCC
can[2] += gnd        # GND
can[1] += can_txd    # D
can[4] += can_rxd    # R
can[6] += can_l      # CANL
can[7] += can_h      # CANH
can[8] += gnd        # RS (High speed)
can[5] += NC         # VREF

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# --- Grounding ---
gnd += cell0

ERC()
