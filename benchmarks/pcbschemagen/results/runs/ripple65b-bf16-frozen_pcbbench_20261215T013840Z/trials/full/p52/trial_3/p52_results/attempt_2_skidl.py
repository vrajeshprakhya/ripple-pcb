from skidl import *

# ==================== NETS ====================
vin12    = Net("VIN12")
gnd      = Net("GND")
vsw      = Net("VSW")
vfb      = Net("VFB")
v4v6     = Net("V4V6")
vdd33    = Net("VDD33")
vref     = Net("VREF")
canh     = Net("CANH")
canl     = Net("CANL")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")
temp_adc = Net("TEMP_ADC")
vbat     = Net("VBAT")
boot     = Net("BOOT")
en_buck  = Net("EN_BUCK")

# ==================== TEMPLATES ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== TPS54302 BUCK: 12V -> 4.56V ====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += vsw          # SW
u1[3] += vin12        # VIN
u1[4] += vfb          # FB
u1[5] += en_buck      # EN
u1[6] += boot         # BOOT

# Bootstrap cap
c_boot = C_0805(value="100nF")
c_boot[1] += vsw
c_boot[2] += boot

# Feedback divider: Vout = 0.8 * (1 + R1/R2) = 0.8 * (1 + 47/10) = 4.56V
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
vfb += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd

# Buck input cap (bulk)
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin12
c_buck_in[2] += gnd

# Buck output cap (bulk)
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += v4v6
c_buck_out[2] += gnd

# Buck input decoupling
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vin12
c_buck_dec[2] += gnd

# Inductor 10uH
l1 = L_0805(value="10uH")
l1[1] += vin12
l1[2] += vsw

# EN divider: 12V * 47k/(100k+47k) = 3.84V > 1.30V threshold
r_en1 = R_0805(value="100k")
r_en2 = R_0805(value="47k")
vin12 += r_en1[1]
r_en1[2] += en_buck
en_buck += r_en2[1]
r_en2[2] += gnd

# ==================== TLV1117-33 LDO: 4.56V -> 3.3V ====================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd          # ADJ/GND
u2[2] += vdd33        # OUTPUT_1
u2[3] += v4v6         # INPUT
u2[4] += vdd33        # OUTPUT_2

# LDO input cap
c_ldo_in = C_0805(value="1uF")
c_ldo_in[1] += v4v6
c_ldo_in[2] += gnd

# LDO output cap
c_ldo_out = C_0805(value="1uF")
c_ldo_out[1] += vdd33
c_ldo_out[2] += gnd

# ==================== SN65HVD230 CAN TRANSCEIVER ====================
u3 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u3[1] += can_tx       # D (TXD)
u3[2] += gnd          # GND
u3[3] += vdd33        # VCC
u3[4] += can_rx       # R (RXD)
u3[5] += vref         # VREF
u3[6] += canl         # CANL
u3[7] += canh         # CANH
u3[8] += gnd          # RS -> GND = high-speed mode

# CAN transceiver decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd33
c_can_dec[2] += gnd

# VREF decoupling
c_vref = C_0805(value="100nF")
c_vref[1] += vref
c_vref[2] += gnd

# CAN bus termination 120 ohm
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

# ==================== STM32F103C8T6 MCU ====================
u4 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power rails
u4[9]  += vdd33       # VDDA
u4[24] += vdd33       # VDD_1
u4[36] += vdd33       # VDD_2
u4[48] += vdd33       # VDD_3
u4[8]  += gnd         # VSSA
u4[23] += gnd         # VSS_1
u4[35] += gnd         # VSS_2
u4[47] += gnd         # VSS_3

# VBAT with decoupling
u4[1] += vbat
c_vbat = C_0805(value="100nF")
c_vbat[1] += vbat
c_vbat[2] += gnd

# NRST pull-up
r_nrst = R_0805(value="10k")
r_nrst[1] += vdd33
r_nrst[2] += u4[7]

# BOOT0 -> GND (normal boot from Flash)
u4[44] += gnd

# CAN TX / RX (PA12 / PA11)
u4[33] += can_tx      # PA12 = CAN_TX
u4[32] += can_rx      # PA11 = CAN_RX

# TEMP_ADC output (PA0 = ADC_IN0)
u4[10] += temp_adc

# MCU decoupling caps
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd33
c_mcu1[2] += gnd

c_mcu2 = C_0805(value="100nF")
c_mcu2[1] += vdd33
c_mcu2[2] += gnd

# Unused MCU pins -> NC
u4[2]  += NC
u4[3]  += NC
u4[4]  += NC
u4[5]  += NC
u4[6]  += NC
u4[11] += NC
u4[12] += NC
u4[13] += NC
u4[14] += NC
u4[15] += NC
u4[16] += NC
u4[17] += NC
u4[18] += NC
u4[19] += NC
u4[20] += NC
u4[21] += NC
u4[22] += NC
u4[25] += NC
u4[26] += NC
u4[27] += NC
u4[28] += NC
u4[29] += NC
u4[30] += NC
u4[31] += NC
u4[34] += NC
u4[37] += NC
u4[38] += NC
u4[39] += NC
u4[40] += NC
u4[41] += NC
u4[42] += NC
u4[43] += NC
u4[45] += NC
u4[46] += NC

ERC()
