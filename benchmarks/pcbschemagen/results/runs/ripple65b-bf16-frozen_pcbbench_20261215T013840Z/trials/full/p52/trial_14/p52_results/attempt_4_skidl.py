from skidl import *

# ===================== NETS =====================
vin12    = Net("VIN12")
gnd      = Net("GND")
v5       = Net("V5")
vdd33    = Net("VDD33")
canh     = Net("CANH")
canl     = Net("CANL")
temp_adc = Net("TEMP_ADC")
sw       = Net("SW")
fb       = Net("FB")
en       = Net("EN")
boot     = Net("BOOT")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")

# ===================== TEMPLATES =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ===================== TPS54302 BUCK: 12V -> 5V =====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] = gnd
u1[2] = sw
u1[3] = vin12
u1[4] = fb
u1[5] = en
u1[6] = boot

# Buck inductor: SW -> L -> V5
l1 = L_0805(value="10uH")
u1[2] += l1[1]
l1[2] += v5

# Feedback divider for ~5.1V: V5 -> 100k -> FB -> 22k -> GND
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="22k")
v5 += r_fb1[1]
r_fb1[2] += u1[4]
u1[4] += r_fb2[1]
r_fb2[2] += gnd

# Enable divider: 12V -> 100k -> EN -> 47k -> GND  (EN ~ 3.84V)
r_en1 = R_0805(value="100k")
r_en2 = R_0805(value="47k")
vin12 += r_en1[1]
r_en1[2] += u1[5]
u1[5] += r_en2[1]
r_en2[2] += gnd

# Bootstrap cap: BOOT -> SW
c_boot = C_0805(value="100nF")
u1[6] += c_boot[1]
c_boot[2] += u1[2]

# Buck input decoupling
c_vin1 = C_0805(value="100nF")
vin12 += c_vin1[1]
c_vin1[2] += gnd
c_vin2 = C_0805(value="10uF")
vin12 += c_vin2[1]
c_vin2[2] += gnd

# Switch node cap
c_sw = C_0805(value="100nF")
sw += c_sw[1]
c_sw[2] += gnd

# V5 output caps
c_v5a = C_0805(value="100nF")
v5 += c_v5a[1]
c_v5a[2] += gnd
c_v5b = C_0805(value="10uF")
v5 += c_v5b[1]
c_v5b[2] += gnd

# ===================== TLV1117-33 LDO: 5V -> 3.3V =====================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd       # ADJ/GND -> GND (fixed 3.3V mode)
u2[2] += vdd33     # OUTPUT_1
u2[3] += v5        # INPUT
u2[4] += vdd33     # OUTPUT_2 (tied to OUTPUT_1)

# LDO input/output decoupling
c_ldi = C_0805(value="100nF")
v5 += c_ldi[1]
c_ldi[2] += gnd
c_ldo = C_0805(value="100nF")
vdd33 += c_ldo[1]
c_ldo[2] += gnd
c_ldo2 = C_0805(value="10uF")
vdd33 += c_ldo2[1]
c_ldo2[2] += gnd

# ===================== STM32F103C8T6 =====================
u3 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power domains
u3[8]  += gnd       # VSSA
u3[9]  += vdd33     # VDDA
u3[23] += gnd       # VSS_1
u3[24] += vdd33     # VDD_1
u3[35] += gnd       # VSS_2
u3[36] += vdd33     # VDD_2
u3[47] += gnd       # VSS_3
u3[48] += vdd33     # VDD_3

# NRST pull-up to 3.3V
r_nrst = R_0805(value="10k")
vdd33 += r_nrst[1]
r_nrst[2] += u3[7]

# BOOT0 -> GND (normal boot from flash)
u3[44] += gnd

# TEMP_ADC on PA0
u3[10] += temp_adc

# CAN_TX on PA12 -> transceiver D
u3[33] += can_tx

# CAN_RX on PA11 <- transceiver R
u3[32] += can_rx

# NC pins on MCU
u3[1]  += NC    # VBAT
u3[2]  += NC    # PC13
u3[3]  += NC    # PC14
u3[4]  += NC    # PC15
u3[5]  += NC    # PD0
u3[6]  += NC    # PD1
u3[11] += NC    # PA1
u3[12] += NC    # PA2
u3[13] += NC    # PA3
u3[14] += NC    # PA4
u3[15] += NC    # PA5
u3[16] += NC    # PA6
u3[17] += NC    # PA7
u3[18] += NC    # PB0
u3[19] += NC    # PB1
u3[20] += NC    # PB2
u3[21] += NC    # PB10
u3[22] += NC    # PB11
u3[25] += NC    # PB12
u3[26] += NC    # PB13
u3[27] += NC    # PB14
u3[28] += NC    # PB15
u3[29] += NC    # PA8
u3[30] += NC    # PA9
u3[31] += NC    # PA10
u3[34] += NC    # PA13 (SWDIO)
u3[37] += NC    # PA14 (SWCLK)
u3[38] += NC    # PA15
u3[39] += NC    # PB3
u3[40] += NC    # PB4
u3[41] += NC    # PB5
u3[42] += NC    # PB6
u3[43] += NC    # PB7
u3[45] += NC    # PB8
u3[46] += NC    # PB9

# MCU decoupling caps
c_mcu1 = C_0805(value="100nF")
vdd33 += c_mcu1[1]
c_mcu1[2] += gnd
c_mcu2 = C_0805(value="100nF")
vdd33 += c_mcu2[1]
c_mcu2[2] += gnd

# ===================== SN65HVD230 CAN TRANSCEIVER =====================
u4 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u4[1] += can_tx    # D (TXD from MCU PA12)
u4[2] += gnd       # GND
u4[3] += vdd33     # VCC
u4[4] += can_rx    # R (RXD to MCU PA11)
u4[5] += NC        # VREF (VCC/2 reference, unused)
u4[6] += canl      # CANL
u4[7] += canh      # CANH
u4[8] += gnd       # RS -> GND (high-speed mode)

# CAN transceiver decoupling
c_can = C_0805(value="100nF")
vdd33 += c_can[1]
c_can[2] += gnd
c_can2 = C_0805(value="10uF")
vdd33 += c_can2[1]
c_can2[2] += gnd

ERC()
