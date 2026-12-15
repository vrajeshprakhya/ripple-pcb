from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v_5v = Net("V_5V")
v_3v3 = Net("V_3V3")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
can_h = Net("CANH")
can_l = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: TPS54302 Buck (12V to 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC # EN floating = enabled
u_buck[6] += u_buck[2] # BOOT to SW

# Buck LC Filter
l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += v_5v

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v_5v
c_out_buck[2] += gnd

# Feedback for ~5V (Vref=0.6V, Rf2=73k, Rf1=10k)
# Using E24: 10k and 100k (gives ~6.6V) or 10k and 47k (gives ~3.4V). 
# To ensure LDO has headroom, we use 10k and 100k for ~6.6V.
rf1 = R_0805(value="10k")
rf2 = R_0805(value="100k")
v_5v += rf2[1]
rf2[2] += u_buck[4]
u_buck[4] += rf1[1]
rf1[2] += gnd

# Buck Decoupling
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Stage 2: TLV1117-33 LDO (5V to 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v_5v
u_ldo[1] += gnd
u_ldo[2] += v_3v3
u_ldo[4] += v_3v3

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v_5v
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += v_3v3
c_out_ldo[2] += gnd

c_dec_ldo = C_0805(value="100nF")
c_dec_ldo[1] += v_3v3
c_dec_ldo[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += v_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[1] += can_tx
u_can[4] += can_rx
u_can[6] += can_l
u_can[7] += can_h
u_can[5] += NC # VREF unused

c_dec_can = C_0805(value="100nF")
c_dec_can[1] += v_3v3
c_dec_can[2] += gnd

# --- MCU: STM32F103C8T6 ---
u_mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power
u_mcu[24] += v_3v3 # VDD_1
u_mcu[36] += v_3v3 # VDD_2
u_mcu[48] += v_3v3 # VDD_3
u_mcu[9] += v_3v3  # VDDA
u_mcu[1] += v_3v3  # VBAT

u_mcu[23] += gnd   # VSS_1
u_mcu[35] += gnd   # VSS_2
u_mcu[47] += gnd   # VSS_3
u_mcu[8] += gnd    # VSSA

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += v_3v3
r_rst[2] += u_mcu[7] # NRST

u_mcu[44] += gnd # BOOT0

# CAN Connectivity
u_mcu[33] += can_tx # PA12 -> CAN_TX
u_mcu[32] += can_rx # PA11 -> CAN_RX

# Sensor Input
u_mcu[10] += temp_adc # PA0 -> TEMP_ADC

# Decoupling for MCU
c_dec_mcu1 = C_0805(value="100nF")
c_dec_mcu1[1] += v_3v3
c_dec_mcu1[2] += gnd

c_dec_mcu2 = C_0805(value="100nF")
c_dec_mcu2[1] += v_3v3
c_dec_mcu2[2] += gnd

# Unused Pins
u_mcu[2] += NC
u_mcu[3] += NC
u_mcu[4] += NC
u_mcu[5] += NC
u_mcu[6] += NC
u_mcu[11] += NC
u_mcu[12] += NC
u_mcu[13] += NC
u_mcu[14] += NC
u_mcu[15] += NC
u_mcu[16] += NC
u_mcu[17] += NC
u_mcu[18] += NC
u_mcu[19] += NC
u_mcu[20] += NC
u_mcu[21] += NC
u_mcu[22] += NC
u_mcu[25] += NC
u_mcu[26] += NC
u_mcu[27] += NC
u_mcu[28] += NC
u_mcu[29] += NC
u_mcu[30] += NC
u_mcu[31] += NC
u_mcu[34] += NC
u_mcu[37] += NC
u_mcu[38] += NC
u_mcu[39] += NC
u_mcu[40] += NC
u_mcu[41] += NC
u_mcu[42] += NC
u_mcu[43] += NC
u_mcu[45] += NC
u_mcu[46] += NC

ERC()
