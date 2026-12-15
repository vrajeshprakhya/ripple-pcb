from skidl import *

# ==================== Nets ====================
vin12   = Net("VIN12")
gnd     = Net("GND")
v5      = Net("V5")
vdd     = Net("VDD")        # 3.3 V rail
canh    = Net("CANH")
canl    = Net("CANL")
temp_adc = Net("TEMP_ADC")

# ==================== Passive Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== ICs ====================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
u2 = Part("test", "TPS54302",      footprint="test:TPS54302")
u3 = Part("test", "TLV1117-33",    footprint="test:TLV1117-33")
u4 = Part("test", "SN65HVD230",    footprint="test:SN65HVD230")

# ==================== TPS54302 Buck (12V -> ~4.4V) ====================
u2[1] += gnd                    # GND
u2[2] += Net("SW")              # Switch node (local net)
u2[3] += vin12                  # VIN
u2[4] += Net("FB")              # FB
u2[5] += NC                     # EN floating = enabled
u2[6] += Net("BOOT")            # BOOT

# Inductor SW -> V5
l1 = L_0805(value="10uH")
u2[2] += l1[1]
l1[2] += v5

# Bootstrap cap BOOT -> SW
c_boot = C_0805(value="100nF")
u2[6] += c_boot[1]
u2[2] += c_boot[2]

# Feedback divider: V5 -> R1(10k) -> R2(2.2k) -> GND, tap -> FB
r1 = R_0805(value="10k")
r2 = R_0805(value="2.2k")
v5    += r1[1]
r1[2] += r2[1]
r2[2] += gnd
r1[2] += u2[4]

# ==================== TLV1117-33 LDO (4.4V -> 3.3V) ====================
u3[1] += gnd                    # ADJ/GND
u3[2] += vdd                    # OUTPUT_1
u3[3] += v5                     # INPUT
u3[4] += vdd                    # OUTPUT_2

# ==================== STM32F103C8T6 ====================
u1[1]  += vdd                   # VBAT
u1[7]  += Net("NRST")           # NRST
u1[8]  += gnd                   # VSSA
u1[9]  += vdd                   # VDDA
u1[10] += temp_adc              # PA0 -> TEMP_ADC output
u1[23] += gnd                   # VSS_1
u1[24] += vdd                   # VDD_1
u1[32] += Net("CAN_RX")         # PA11
u1[33] += Net("CAN_TX")         # PA12
u1[35] += gnd                   # VSS_2
u1[36] += vdd                   # VDD_2
u1[44] += gnd                   # BOOT0 -> GND (boot from flash)
u1[47] += gnd                   # VSS_3
u1[48] += vdd                   # VDD_3

# Unused MCU pins -> NC
for p in [2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,21,22,
          25,26,27,28,29,30,31,34,37,38,39,40,41,42,43,45,46]:
    u1[p] += NC

# NRST pull-up
r_nrst = R_0805(value="10k")
vdd    += r_nrst[1]
u1[7]  += r_nrst[2]

# ==================== SN65HVD230 CAN Transceiver ====================
u4[1] += u1[33]                 # D (TXD) <- MCU PA12
u4[2] += gnd                    # GND
u4[3] += vdd                    # VCC
u4[4] += u1[32]                 # R (RXD) -> MCU PA11
u4[5] += Net("VREF")            # VREF
u4[6] += canl                   # CANL
u4[7] += canh                   # CANH
u4[8] += gnd                    # RS -> GND (high-speed mode)

# VREF bypass cap
c_vref = C_0805(value="100nF")
u4[5] += c_vref[1]
c_vref[2] += gnd

# ==================== Decoupling Capacitors ====================
# Buck input
c_in  = C_0805(value="100nF")
c_in[1] += vin12
c_in[2] += gnd

# LDO input (V5)
c_v5  = C_0805(value="100nF")
c_v5[1] += v5
c_v5[2] += gnd

# LDO output / MCU / CAN (VDD)
c_vdd1 = C_0805(value="100nF")
c_vdd1[1] += vdd
c_vdd1[2] += gnd

c_vdd2 = C_0805(value="100nF")
c_vdd2[1] += vdd
c_vdd2[2] += gnd

# Bulk caps
c_bulk1 = C_0805(value="10uF")
c_bulk1[1] += vdd
c_bulk1[2] += gnd

c_bulk2 = C_0805(value="10uF")
c_bulk2[1] += v5
c_bulk2[2] += gnd

ERC()
