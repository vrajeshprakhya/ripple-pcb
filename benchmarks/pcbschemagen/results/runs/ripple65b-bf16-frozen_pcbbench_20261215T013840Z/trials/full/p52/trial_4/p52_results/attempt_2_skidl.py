from skidl import *

# ===================== NETS =====================
vin12    = Net("VIN12")
gnd      = Net("GND")
v5       = Net("V5")
v33      = Net("V33")
vref     = Net("VREF")
canh     = Net("CANH")
canl     = Net("CANL")
temp_adc = Net("TEMP_ADC")
sw       = Net("SW")
fb       = Net("FB")
en       = Net("EN")
boot     = Net("BOOT")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")

# ===================== TPS54302 BUCK: 12V -> 5V =====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW
u1[3] += vin12        # VIN
u1[4] += fb           # FB
u1[5] += en           # EN
u1[6] += boot         # BOOT

# Buck inductor: SW -> L -> V5
l1 = Part("test", "L", value="10uH", footprint="test:L_0805")
sw += l1[1]
l1[2] += v5

# Feedback divider: V5 -> R1 -> FB -> R2 -> GND  (Vout = 0.8*(1+R1/R2) = 5.25V)
r1 = Part("test", "R", value="100k", footprint="test:R_0805")
r2 = Part("test", "R", value="18k",  footprint="test:R_0805")
v5 += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# EN divider: VIN12 -> R3 -> EN -> R4 -> GND  (EN ~ 4.86V > 1.3V)
r3 = Part("test", "R", value="100k", footprint="test:R_0805")
r4 = Part("test", "R", value="68k",  footprint="test:R_0805")
vin12 += r3[1]
r3[2] += en
en += r4[1]
r4[2] += gnd

# Bootstrap cap: BOOT to SW
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
boot += c1[1]
c1[2] += sw

# TPS54302 decoupling
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
vin12 += c2[1]
c2[2] += gnd

# Input caps
c3 = Part("test", "C", value="10uF", footprint="test:C_0805")
vin12 += c3[1]
c3[2] += gnd

# 5V output caps
c4 = Part("test", "C", value="22uF", footprint="test:C_0805")
c5 = Part("test", "C", value="100nF", footprint="test:C_0805")
v5 += c4[1], c5[1]
c4[2] += gnd
c5[2] += gnd

# ===================== TLV1117-33 LDO: 5V -> 3.3V =====================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd     # ADJ/GND (fixed 3.3V mode)
u2[2] += v33     # OUTPUT_1
u2[3] += v5      # INPUT
u2[4] += v33     # OUTPUT_2 (paralleled with OUTPUT_1)

# LDO decoupling
c6 = Part("test", "C", value="100nF", footprint="test:C_0805")
v5 += c6[1]
c6[2] += gnd

# 3.3V output caps
c7 = Part("test", "C", value="10uF", footprint="test:C_0805")
c8 = Part("test", "C", value="100nF", footprint="test:C_0805")
v33 += c7[1], c8[1]
c7[2] += gnd
c8[2] += gnd

# ===================== SN65HVD230 CAN TRANSCEIVER =====================
u3 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u3[1] += can_tx    # D (TXD from MCU)
u3[2] += gnd       # GND
u3[3] += v33       # VCC
u3[4] += can_rx    # R (RXD to MCU)
u3[5] += vref      # VREF (VCC/2)
u3[6] += canl      # CANL
u3[7] += canh      # CANH
u3[8] += gnd       # RS (high-speed mode)

# VREF decoupling
c9 = Part("test", "C", value="100nF", footprint="test:C_0805")
vref += c9[1]
c9[2] += gnd

# CAN transceiver decoupling
c10 = Part("test", "C", value="100nF", footprint="test:C_0805")
v33 += c10[1]
c10[2] += gnd

# ===================== STM32F103C8T6 MCU =====================
u4 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power / Ground
u4[9]  += v33    # VDDA
u4[24] += v33    # VDD_1
u4[36] += v33    # VDD_2
u4[48] += v33    # VDD_3
u4[8]  += gnd    # VSSA
u4[23] += gnd    # VSS_1
u4[35] += gnd    # VSS_2
u4[47] += gnd    # VSS_3
u4[1]  += v33    # VBAT

# NRST pull-up
r5 = Part("test", "R", value="10k", footprint="test:R_0805")
v33 += r5[1]
r5[2] += u4[7]   # NRST

# BOOT0 -> GND (normal boot from Flash)
u4[44] += gnd

# CAN interface: PA11 (pin 32) RX, PA12 (pin 33) TX
u4[32] += can_rx
u4[33] += can_tx

# Temperature ADC input: PA0 (pin 10, ADC_IN0)
u4[10] += temp_adc

# Unused pins -> NC
for p in [2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,21,22,
          25,26,27,28,29,30,31,34,37,38,39,40,41,42,43,45,46]:
    u4[p] += NC

# MCU decoupling
c11 = Part("test", "C", value="100nF", footprint="test:C_0805")
v33 += c11[1]
c11[2] += gnd

ERC()
