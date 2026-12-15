from skidl import *

# ==================== Nets ====================
vin12     = Net("VIN12")
gnd       = Net("GND")
vout_5v   = Net("VOUT_5V")
vdd_33    = Net("VDD_33")
canh      = Net("CANH")
canl      = Net("CANL")
temp_adc  = Net("TEMP_ADC")
can_txd   = Net("CAN_TXD")
can_rxd   = Net("CAN_RXD")
vref      = Net("VREF")
sw_node   = Net("SW_NODE")
boot_node = Net("BOOT_NODE")
fb_node   = Net("FB_NODE")

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== TPS54302 Buck: 12V -> ~4.8V ====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw_node      # SW
u1[3] += vin12        # VIN
u1[4] += fb_node      # FB  (only to divider midpoint)
u1[5] += NC           # EN floating -> defaults to enabled
u1[6] += boot_node    # BOOT

# Buck inductor: SW -> VOUT_5V
l1 = L_0805(value="10uH")
l1[1] += sw_node
l1[2] += vout_5v

# Bootstrap capacitor: BOOT to SW
c_boot = C_0805(value="100nF")
c_boot[1] += boot_node
c_boot[2] += sw_node

# Feedback divider: VOUT_5V -> R1 -> FB -> R2 -> GND
# Vout = 0.8*(1 + 10k/2k) = 4.8V
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2k")
r_fb1[1] += vout_5v
r_fb1[2] += fb_node
u1[4] += fb_node
fb_node += r_fb2[1]
r_fb2[2] += gnd

# Input capacitor (12V rail)
c_in = C_0805(value="10uF")
c_in[1] += vin12
c_in[2] += gnd

# Output capacitor (4.8V rail)
c_out = C_0805(value="22uF")
c_out[1] += vout_5v
c_out[2] += gnd

# TPS54302 100nF decoupling (VIN to GND)
c1 = C_0805(value="100nF")
c1[1] += u1[3]
c1[2] += u1[1]

# ==================== TLV1117-33 LDO: 4.8V -> 3.3V ====================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd          # ADJ/GND
u2[2] += vdd_33       # OUTPUT_1
u2[3] += vout_5v      # INPUT
u2[4] += vdd_33       # OUTPUT_2

# LDO input bulk capacitor
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += u2[3]
c_ldo_in[2] += u2[1]

# LDO output bulk capacitor
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_33
c_ldo_out[2] += gnd

# TLV1117-33 100nF decoupling (INPUT to GND)
c2 = C_0805(value="100nF")
c2[1] += u2[3]
c2[2] += u2[1]

# ==================== SN65HVD230 CAN Transceiver ====================
u3 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u3[1] += can_txd      # D  (TXD from MCU)
u3[2] += gnd          # GND
u3[3] += vdd_33       # VCC
u3[4] += can_rxd      # R  (RXD to MCU)
u3[5] += vref         # VREF (VCC/2)
u3[6] += canl         # CANL
u3[7] += canh         # CANH
u3[8] += gnd          # RS -> GND (high-speed mode)

# SN65HVD230 100nF decoupling (VCC to GND)
c3 = C_0805(value="100nF")
c3[1] += u3[3]
c3[2] += u3[2]

# ==================== STM32F103C8T6 ====================
u4 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
u4[1]  += vdd_33      # VBAT -> VDD_33 (backup)
u4[8]  += gnd         # VSSA
u4[9]  += vdd_33      # VDDA
u4[23] += gnd         # VSS_1
u4[24] += vdd_33      # VDD_1
u4[35] += gnd         # VSS_2
u4[36] += vdd_33      # VDD_2
u4[47] += gnd         # VSS_3
u4[48] += vdd_33      # VDD_3

# Signal pins
u4[10] += temp_adc    # PA0 / ADC_IN0 -> TEMP_ADC
u4[32] += can_rxd     # PA11 / CAN_RX
u4[33] += can_txd     # PA12 / CAN_TX

# NRST pull-up (10k to VDD_33)
r_nrst = R_0805(value="10k")
r_nrst[1] += vdd_33
r_nrst[2] += u4[7]

# BOOT0 pull-down (10k to GND for normal boot from Flash)
r_boot = R_0805(value="10k")
r_boot[1] += u4[44]
r_boot[2] += gnd

# STM32 100nF decoupling caps (each VDD pin to GND)
c4 = C_0805(value="100nF")
c4[1] += u4[9]
c4[2] += u4[8]

c5 = C_0805(value="100nF")
c5[1] += u4[24]
c5[2] += u4[23]

c6 = C_0805(value="100nF")
c6[1] += u4[36]
c6[2] += u4[35]

c7 = C_0805(value="100nF")
c7[1] += u4[48]
c7[2] += u4[47]

# Unused STM32 pins -> NC
for p in [2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,21,22,25,26,27,28,29,30,31,
          34,37,38,39,40,41,42,43,45,46]:
    u4[p] += NC

# ==================== ERC ====================
ERC()
