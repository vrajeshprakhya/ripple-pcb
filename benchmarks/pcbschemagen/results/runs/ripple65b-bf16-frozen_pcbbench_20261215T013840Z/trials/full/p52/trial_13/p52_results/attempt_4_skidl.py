from skidl import *

# ============================================================
# Nets
# ============================================================
vin12    = Net("VIN12")     # 12V input
gnd      = Net("GND")
v5v      = Net("V5V")       # Buck output (~4.56V)
v3v3     = Net("V3V3")      # LDO output (3.3V)
sw       = Net("SW")        # Buck switch node
fb       = Net("FB")        # Buck feedback
boot     = Net("BOOT")      # Buck bootstrap
en       = Net("EN")        # Buck enable (driven by divider)
canh     = Net("CANH")      # CAN high output
canl     = Net("CANL")      # CAN low output
temp_adc = Net("TEMP_ADC")  # Temperature ADC input
can_tx   = Net("CAN_TX")    # Internal CAN TX (MCU PA12 -> transceiver D)
can_rx   = Net("CAN_RX")    # Internal CAN RX (transceiver R -> MCU PA11)
can_vref = Net("CAN_VREF")  # CAN transceiver VREF

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ============================================================
# TPS54302 Buck Regulator: 12V -> ~4.56V
# ============================================================
tps = Part("test", "TPS54302", footprint="test:TPS54302")
tps[1] += gnd        # GND
tps[2] += sw         # SW
tps[3] += vin12      # VIN
tps[4] += fb         # FB
tps[5] += en         # EN (driven by divider, > 1.30V)
tps[6] += boot       # BOOT

# Buck inductor: SW -> V5V
l1 = L_0805(value="10uH")
sw += l1[1]
l1[2] += v5v

# Feedback divider: Vout = 0.8V * (1 + Rtop/Rbot) = 0.8*(1+47k/10k) = 4.56V
r_fb_top = R_0805(value="47k")
r_fb_bot = R_0805(value="10k")
fb += r_fb_top[1]
r_fb_top[2] += r_fb_bot[1]
r_fb_bot[2] += gnd

# EN divider: 12V * 47k/(100k+47k) = 4.4V > 1.30V (enabled)
r_en_top = R_0805(value="100k")
r_en_bot = R_0805(value="47k")
vin12 += r_en_top[1]
r_en_top[2] += en
en += r_en_bot[1]
r_en_bot[2] += gnd

# Bootstrap capacitor: BOOT to SW
c_boot = C_0805(value="100nF")
boot += c_boot[1]
c_boot[2] += sw

# Input decoupling for buck
c_in = C_0805(value="100nF")
vin12 += c_in[1]
c_in[2] += gnd

# ============================================================
# TLV1117-33 LDO: ~4.56V -> 3.3V
# ============================================================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[1] += gnd        # ADJ/GND
ldo[2] += v3v3       # OUTPUT_1
ldo[3] += v5v        # INPUT
ldo[4] += v3v3       # OUTPUT_2 (parallel output pin)

# LDO input decoupling
c_ldo_in = C_0805(value="100nF")
v5v += c_ldo_in[1]
c_ldo_in[2] += gnd

# LDO output decoupling (bulk)
c_ldo_out = C_0805(value="10uF")
v3v3 += c_ldo_out[1]
c_ldo_out[2] += gnd

# ============================================================
# SN65HVD230 CAN Transceiver
# ============================================================
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += can_tx     # D (TXD from controller)
can[2] += gnd        # GND
can[3] += v3v3       # VCC
can[4] += can_rx     # R (RXD to controller)
can[5] += can_vref   # VREF
can[6] += canl       # CANL
can[7] += canh       # CANH
can[8] += gnd        # RS (GND = high-speed mode)

# VREF bypass
c_vref = C_0805(value="100nF")
can_vref += c_vref[1]
c_vref[2] += gnd

# CAN transceiver decoupling
c_can = C_0805(value="100nF")
v3v3 += c_can[1]
c_can[2] += gnd

# CAN bus termination: 120 ohm between CANH and CANL
r_term = R_0805(value="120")
canh += r_term[1]
r_term[2] += canl

# ============================================================
# STM32F103C8T6 MCU
# ============================================================
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
mcu[9]  += v3v3      # VDDA
mcu[24] += v3v3      # VDD_1
mcu[36] += v3v3      # VDD_2
mcu[48] += v3v3      # VDD_3
mcu[8]  += gnd       # VSSA
mcu[23] += gnd       # VSS_1
mcu[35] += gnd       # VSS_2
mcu[47] += gnd       # VSS_3

# Reset: 10k pull-up + 100nF
r_nrst = R_0805(value="10k")
v3v3 += r_nrst[1]
r_nrst[2] += mcu[7]  # NRST
c_nrst = C_0805(value="100nF")
mcu[7] += c_nrst[1]
c_nrst[2] += gnd

# BOOT0 -> GND (boot from Flash)
mcu[44] += gnd

# TEMP_ADC input -> PA0
temp_adc += mcu[10]

# CAN interface
mcu[32] += can_tx    # PA11 (CAN_RX pin, MCU TX toward transceiver D)
mcu[33] += can_rx    # PA12 (CAN_TX pin, MCU RX from transceiver R)

# Debug pins
mcu[34] += NC        # PA13 SWDIO - unused
mcu[37] += NC        # PA14 SWCLK - unused

# All other MCU pins -> NC
mcu[1]  += NC   # VBAT
mcu[2]  += NC   # PC13
mcu[3]  += NC   # PC14-OSC32_IN
mcu[4]  += NC   # PC15-OSC32_OUT
mcu[5]  += NC   # PD0-OSC_IN
mcu[6]  += NC   # PD1-OSC_OUT
mcu[11] += NC   # PA1
mcu[12] += NC   # PA2
mcu[13] += NC   # PA3
mcu[14] += NC   # PA4
mcu[15] += NC   # PA5
mcu[16] += NC   # PA6
mcu[17] += NC   # PA7
mcu[18] += NC   # PB0
mcu[19] += NC   # PB1
mcu[20] += NC   # PB2 (BOOT1)
mcu[21] += NC   # PB10
mcu[22] += NC   # PB11
mcu[25] += NC   # PB12
mcu[26] += NC   # PB13
mcu[27] += NC   # PB14
mcu[28] += NC   # PB15
mcu[29] += NC   # PA8
mcu[30] += NC   # PA9
mcu[31] += NC   # PA10
mcu[38] += NC   # PA15
mcu[39] += NC   # PB3
mcu[40] += NC   # PB4
mcu[41] += NC   # PB5
mcu[42] += NC   # PB6
mcu[43] += NC   # PB7
mcu[45] += NC   # PB8
mcu[46] += NC   # PB9

# MCU decoupling caps (one per VDD pin)
c_mcu1 = C_0805(value="100nF")
mcu[9]  += c_mcu1[1]
c_mcu1[2] += gnd
c_mcu2 = C_0805(value="100nF")
mcu[24] += c_mcu2[1]
c_mcu2[2] += gnd
c_mcu3 = C_0805(value="100nF")
mcu[36] += c_mcu3[1]
c_mcu3[2] += gnd
c_mcu4 = C_0805(value="100nF")
mcu[48] += c_mcu4[1]
c_mcu4[2] += gnd

ERC()
