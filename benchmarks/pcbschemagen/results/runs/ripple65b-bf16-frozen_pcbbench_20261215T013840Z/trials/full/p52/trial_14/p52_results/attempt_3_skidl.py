from skidl import *

# ===================== NETS =====================
vin12     = Net("VIN12")
gnd       = Net("GND")
v5        = Net("V5")
vdd33     = Net("VDD33")
canh      = Net("CANH")
canl      = Net("CANL")
temp_adc  = Net("TEMP_ADC")
sw_node   = Net("SW")
fb_node   = Net("FB")
en_node   = Net("EN")
boot_node = Net("BOOT")

# ===================== TEMPLATES =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ===================== TPS54302 BUCK: 12V -> ~5.1V =====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] = gnd          # GND
u1[3] = vin12        # VIN
u1[2] = sw_node      # SW
u1[4] = fb_node      # FB
u1[5] = en_node      # EN
u1[6] = boot_node    # BOOT

# Buck inductor: SW -> L -> V5
l1 = L_0805(value="10uH")
u1[2] += l1[1]
l1[2] += v5

# Feedback divider: V5 -> R1 -> FB -> R2 -> GND  (Vout ~ 5.13V)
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

# Buck input decoupling (VIN12)
c_vin1 = C_0805(value="100nF")
vin12 += c_vin1[1]
c_vin1[2] += gnd
c_vin2 = C_0805(value="10uF")
vin12 += c_vin2[1]
c_vin2[2] += gnd

# Switch node cap
c_sw = C_0805(value="100nF")
sw_node += c_sw[1]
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
u2[3] += v5          # INPUT
u2[1] += gnd         # ADJ/GND
u2[2] += vdd33       # OUTPUT_1
u2[4] += vdd33       # OUTPUT_2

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

# Power pins
u3[1]  += vdd33      # VBAT (RTC backup)
u3[8]  += gnd        # VSSA
u3[9]  += vdd33      # VDDA
u3[23] += gnd        # VSS_1
u3[24] += vdd33      # VDD_1
u3[35] += gnd        # VSS_2
u3[36] += vdd33      # VDD_2
u3[47] += gnd        # VSS_3
u3[48] += vdd33      # VDD_3

# Reset + boot
r_nrst = R_0805(value="10k")
vdd33 += r_nrst[1]
r_nrst[2] += u3[7]   # NRST pull-up
u3[44] += gnd        # BOOT0 -> GND (boot from flash)

# TEMP_ADC output (PA0 / ADC_IN0)
u3[10] += temp_adc   # PA0

# CAN TX (PA12) -> transceiver D
# CAN RX (PA11) <- transceiver R
# (connected via transceiver below)

# Unused MCU pins -> NC
for p in [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17,
          18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31,
          34, 37, 38, 39, 40, 41, 42, 43, 45, 46]:
    u3[p] += NC

# MCU decoupling caps (per VDD pin)
c_mcu1 = C_0805(value="100nF"); vdd33 += c_mcu1[1]; c_mcu1[2] += gnd
c_mcu2 = C_0805(value="100nF"); vdd33 += c_mcu2[1]; c_mcu2[2] += gnd
c_mcu3 = C_0805(value="100nF"); vdd33 += c_mcu3[1]; c_mcu3[2] += gnd

# ===================== SN65HVD230 CAN TRANSCEIVER =====================
u4 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u4[1] += u3[33]      # D (TXD) <- MCU PA12 (CAN_TX)
u4[2] += gnd         # GND
u4[3] += vdd33       # VCC
u4[4] += u3[32]      # R (RXD) -> MCU PA11 (CAN_RX)
u4[5] += NC          # VREF (leave floating)
u4[6] += canl        # CANL output
u4[7] += canh        # CANH output
u4[8] += gnd         # RS -> GND (high-speed mode)

# CAN transceiver decoupling
c_can = C_0805(value="100nF")
vdd33 += c_can[1]
c_can[2] += gnd

ERC()
