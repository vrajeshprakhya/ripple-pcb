from skidl import *

# ==================== Nets ====================
vin12    = Net("VIN12")
gnd      = Net("GND")
v5       = Net("V5")
v33      = Net("V33")
canh     = Net("CANH")
canl     = Net("CANL")
temp_adc = Net("TEMP_ADC")
sw       = Net("SW")
boot     = Net("BOOT")
fb       = Net("FB")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")
vref     = Net("VREF")
en       = Net("EN")

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== TPS54302 Buck (12V -> 5V) ====================
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[1] += gnd       # GND
buck[2] += sw        # SW
buck[3] += vin12     # VIN
buck[4] += fb        # FB
buck[5] += en        # EN
buck[6] += boot      # BOOT

# EN enable divider (VIN12 -> 10k -> EN -> 10k -> GND) => ~6V at EN
r_en1 = R_0805(value="10k")
r_en2 = R_0805(value="10k")
vin12 += r_en1[1]
r_en1[2] += en
en += r_en2[1]
r_en2[2] += gnd

# Buck input decoupling
c_buck_in = C_0805(value="100nF")
c_buck_in[1] += vin12
c_buck_in[2] += gnd

# Bootstrap capacitor (BOOT to SW)
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += sw

# Buck inductor (SW -> 5V)
l_buck = L_0805(value="10uH")
l_buck[1] += sw
l_buck[2] += v5

# Feedback divider: Vout = 0.8V * (1 + R1/R2) = 0.8 * (1 + 10k/1.8k) ~ 5.24V
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="1.8k")
v5 += r_fb1[1]
r_fb1[2] += fb
fb += r_fb2[1]
r_fb2[2] += gnd

# 5V output bulk + HF decoupling
c_v5_bulk = C_0805(value="100uF")
c_v5_bulk[1] += v5
c_v5_bulk[2] += gnd
c_v5_hf = C_0805(value="100nF")
c_v5_hf[1] += v5
c_v5_hf[2] += gnd

# ==================== TLV1117-33 LDO (5V -> 3.3V) ====================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[1] += gnd        # ADJ/GND
ldo[2] += v33        # OUTPUT_1
ldo[3] += v5         # INPUT
ldo[4] += v33        # OUTPUT_2 (paralleled with OUTPUT_1)

# LDO input decoupling (5V -> GND)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += v5
c_ldo_in[2] += gnd

# LDO output decoupling (3.3V -> GND)
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += v33
c_ldo_out[2] += gnd

# ==================== STM32F103C8T6 MCU ====================
stm32 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
stm32[9]  += v33     # VDDA
stm32[24] += v33     # VDD_1
stm32[36] += v33     # VDD_2
stm32[48] += v33     # VDD_3
stm32[8]  += gnd     # VSSA
stm32[23] += gnd     # VSS_1
stm32[35] += gnd     # VSS_2
stm32[47] += gnd     # VSS_3

# Reset and boot
r_nrst = R_0805(value="10k")
v33 += r_nrst[1]
r_nrst[2] += stm32[7]   # NRST pull-up

r_boot0 = R_0805(value="10k")
v33 += r_boot0[1]
r_boot0[2] += stm32[44] # BOOT0 pull-up

# CAN TX / RX
stm32[33] += can_tx   # PA12 = CAN_TX
stm32[32] += can_rx   # PA11 = CAN_RX

# TEMP_ADC output (PA0 = ADC_IN0)
stm32[10] += temp_adc # PA0

# MCU decoupling (4x 100nF from V33 to GND)
for i in range(4):
    c_mcu = C_0805(value="100nF")
    c_mcu[1] += v33
    c_mcu[2] += gnd

# Unused MCU pins -> NC (only pins that physically exist on LQFP-48)
stm32[1]  += NC   # VBAT
stm32[2]  += NC   # PC13-TAMPER-RTC
stm32[3]  += NC   # PC14-OSC32_IN
stm32[4]  += NC   # PC15-OSC32_OUT
stm32[5]  += NC   # PD0-OSC_IN
stm32[6]  += NC   # PD1-OSC_OUT
stm32[11] += NC   # PA1
stm32[12] += NC   # PA2
stm32[13] += NC   # PA3
stm32[14] += NC   # PA4
stm32[15] += NC   # PA5
stm32[16] += NC   # PA6
stm32[17] += NC   # PA7
stm32[18] += NC   # PB0
stm32[19] += NC   # PB1
stm32[20] += NC   # PB2
stm32[21] += NC   # PB10
stm32[22] += NC   # PB11
stm32[25] += NC   # PB12
stm32[26] += NC   # PB13
stm32[27] += NC   # PB14
stm32[28] += NC   # PB15
stm32[29] += NC   # PA8
stm32[30] += NC   # PA9
stm32[31] += NC   # PA10
stm32[34] += NC   # PA13
stm32[37] += NC   # PA14
stm32[38] += NC   # PA15
stm32[39] += NC   # PB3
stm32[40] += NC   # PB4
stm32[41] += NC   # PB5
stm32[42] += NC   # PB6
stm32[43] += NC   # PB7
stm32[45] += NC   # PB8
stm32[46] += NC   # PB9

# ==================== SN65HVD230 CAN Transceiver ====================
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += can_tx     # D (TXD from MCU)
can[2] += gnd        # GND
can[3] += v33        # VCC
can[4] += can_rx     # R (RXD to MCU)
can[5] += vref       # VREF
can[6] += canl       # CANL
can[7] += canh       # CANH
can[8] += gnd        # RS -> GND for high-speed mode

# CAN transceiver decoupling
c_can = C_0805(value="100nF")
c_can[1] += v33
c_can[2] += gnd

# VREF bypass cap
c_vref = C_0805(value="100nF")
c_vref[1] += vref
c_vref[2] += gnd

ERC()
