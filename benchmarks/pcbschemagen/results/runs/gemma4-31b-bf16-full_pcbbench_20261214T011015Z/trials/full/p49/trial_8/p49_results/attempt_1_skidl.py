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

chg_out = Net("CHG")
dsg_out = Net("DSG")

sda = Net("SDA")
scl = Net("SCL")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Section ---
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

# --- AFE Section (BQ76920) ---
afe = Part("test", "BQ76920", footprint="test:BQ76920")
afe[10] += pack_plus    # BAT
afe[3] += pack_minus    # VSS
afe[19] += pack_plus    # REGSRC
afe[18] += NC           # REGOUT (Internal LDO)

# Cell connections
afe[17] += cell0        # VC0 (PACK-)
afe[16] += cell1        # VC1
afe[15] += cell2        # VC2
afe[14] += cell3        # VC3
afe[13] += cell4        # VC4
afe[12] += cell5        # VC5 (PACK+)

# Cell0 is PACK-, Cell5 is PACK+
cell0 += pack_minus
cell5 += pack_plus

# Current Sense
srp = Net("SRP")
srn = Net("SRN")
afe[8] += srp
afe[9] += srn

# Other AFE pins
afe[7] += C_0805(value="100nF")[1] # CAP1
C_0805(value="100nF")[2] += pack_minus # CAP1 to VSS (Approx)
# Note: CAP1 is usually to VSS. Re-instantiating for clarity:
c_cap1 = C_0805(value="100nF")
afe[7] += c_cap1[1]
c_cap1[2] += pack_minus

afe[6] += NC            # TS1
afe[20] += NC           # ALERT

# I2C
afe[4] += sda
afe[5] += scl
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda += r_sda[2]
scl += r_scl[2]

# --- FET Driver Section (BQ76200) ---
drv = Part("test", "BQ76200", footprint="test:BQ76200")
drv[2] += pack_plus     # BAT
drv[8] += pack_minus    # VSS
drv[11] += pack_plus    # PACK

# Logic from AFE to Driver
drv[4] += afe[2]        # CHG_EN <- AFE CHG
drv[6] += afe[1]        # DSG_EN <- AFE DSG
drv[5] += vdd_3v3       # CP_EN (Enable charge pump)
drv[7] += vdd_3v3       # PMON_EN
drv[9] += NC            # PCHG_EN

# Driver Outputs
drv[16] += chg_out      # CHG
drv[12] += dsg_out      # DSG
drv[14] += NC           # PCHG
drv[1] += NC            # VDDCP
drv[10] += NC           # PACKDIV

# --- CAN Transceiver Section (SN65HVD230) ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3       # VCC
can[2] += gnd           # GND
can[8] += gnd           # RS (High speed)
can[1] += can_txd       # D
can[4] += can_rxd       # R
can[7] += can_h         # CANH
can[6] += can_l         # CANL
can[5] += NC            # VREF

# Decoupling for CAN
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# Final Grounding
gnd += pack_minus

ERC()
