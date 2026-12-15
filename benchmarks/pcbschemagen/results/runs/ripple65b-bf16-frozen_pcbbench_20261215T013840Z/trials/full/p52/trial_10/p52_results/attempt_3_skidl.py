from skidl import *

# ==================== Nets ====================
vin12    = Net("VIN12")     # 12V input
gnd      = Net("GND")       # system ground
v5       = Net("V5")        # buck output ~4.8V
v3v3     = Net("V3V3")      # LDO output 3.3V
vsw      = Net("VSW")       # buck switch node
canh     = Net("CANH")      # CAN high output
canl     = Net("CANL")      # CAN low output
temp_adc = Net("TEMP_ADC")  # temperature sensor ADC input

# Internal nets
fb_net   = Net("FB")
en_net   = Net("EN")
boot_net = Net("BOOT")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")
vref     = Net("VREF")

# ==================== Passive Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== TPS54302 Buck (VIN12 -> V5) ====================
tps = Part("test", "TPS54302", footprint="test:TPS54302")
tps[1] += gnd                # GND
tps[2] += vsw                # SW
tps[3] += vin12              # VIN
tps[4] += fb_net             # FB
tps[5] += en_net             # EN
tps[6] += boot_net           # BOOT

# Feedback divider: Vout = 0.8*(1+R1/R2) = 0.8*(1+100k/20k) = 4.8V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="20k")
tps[4] += r_fb1[1]
r_fb1[2] += v5
v5 += r_fb2[1]
r_fb2[2] += gnd

# EN enable divider: 12V * 47k/(100k+47k) = 3.84V > 1.3V threshold
r_en1 = R_0805(value="100k")
r_en2 = R_0805(value="47k")
tps[5] += r_en1[2]
r_en1[1] += vin12
vin12 += r_en2[1]
r_en2[2] += gnd

# Bootstrap capacitor BOOT -> SW
c_boot = C_0805(value="100nF")
tps[6] += c_boot[1]
c_boot[2] += vsw

# Buck inductor SW -> V5
l1 = L_0805(value="10u")
tps[2] += l1[1]
l1[2] += v5

# Buck input decoupling
c_vin = C_0805(value="100nF")
vin12 += c_vin[1]
c_vin[2] += gnd

# ==================== TLV1117-33 LDO (V5 -> V3V3) ====================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[1] += gnd                # ADJ/GND (fixed 3.3V)
ldo[2] += v3v3               # OUTPUT_1
ldo[3] += v5                 # INPUT
ldo[4] += v3v3               # OUTPUT_2

# LDO input decoupling
c_ldo_in = C_0805(value="100nF")
v5 += c_ldo_in[1]
c_ldo_in[2] += gnd

# LDO output decoupling
c_ldo_out = C_0805(value="100nF")
v3v3 += c_ldo_out[1]
c_ldo_out[2] += gnd

# 3.3V bulk capacitor
c_bulk = C_0805(value="10uF")
v3v3 += c_bulk[1]
c_bulk[2] += gnd

# ==================== SN65HVD230 CAN Transceiver ====================
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += can_tx             # D (TXD from MCU)
can[2] += gnd                # GND
can[3] += v3v3               # VCC
can[4] += can_rx             # R (RXD to MCU)
can[5] += vref               # VREF
can[6] += canl               # CANL output
can[7] += canh               # CANH output
can[8] += gnd                # RS -> GND = high-speed mode

# VREF bypass
c_vref = C_0805(value="100nF")
can[5] += c_vref[1]
c_vref[2] += gnd

# CAN transceiver decoupling
c_can = C_0805(value="100nF")
can[3] += c_can[1]
c_can[2] += gnd

# ==================== STM32F103C8T6 MCU ====================
stm = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
stm[8]  += gnd               # VSSA
stm[9]  += v3v3              # VDDA
stm[23] += gnd               # VSS_1
stm[24] += v3v3              # VDD_1
stm[35] += gnd               # VSS_2
stm[36] += v3v3              # VDD_2
stm[47] += gnd               # VSS_3
stm[48] += v3v3              # VDD_3

# Reset circuit: 10k pull-up + 100nF
r_nrst = R_0805(value="10k")
v3v3 += r_nrst[1]
stm[7] += r_nrst[2]
c_nrst = C_0805(value="100nF")
stm[7] += c_nrst[1]
c_nrst[2] += gnd

# BOOT0 -> GND (boot from Flash)
stm[44] += gnd

# CAN interface: PB12 (RX) and PB13 (TX)
stm[25] += can[4]            # PB12 CAN_RX <- transceiver R
stm[26] += can[1]            # PB13 CAN_TX -> transceiver D

# Temperature sensor ADC input on PA0
stm[10] += temp_adc          # PA0 / ADC_IN0

# Decoupling capacitors on each supply pair
c_stm1 = C_0805(value="100nF")
stm[9] += c_stm1[1]
c_stm1[2] += gnd

c_stm2 = C_0805(value="100nF")
stm[24] += c_stm2[1]
c_stm2[2] += gnd

c_stm3 = C_0805(value="100nF")
stm[36] += c_stm3[1]
c_stm3[2] += gnd

c_stm4 = C_0805(value="100nF")
stm[48] += c_stm4[1]
c_stm4[2] += gnd

# Unused MCU pins -> NC
nc_pins = [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
           21, 22, 27, 28, 29, 30, 31, 32, 33, 34, 37, 38, 39, 40,
           41, 42, 43, 45, 46]
for p in nc_pins:
    stm[p] += NC

ERC()
