from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v_intermediate = Net("V_INT")
vdd_3v3 = Net("VDD_3V3")
canh_net = Net("CANH")
canl_net = Net("CANL")
temp_adc_net = Net("TEMP_ADC")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: TPS54302 Buck ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC # EN floating = enabled

l_buck = L_0805(value="10uH")
u_buck[2] += l_buck[1]
l_buck[2] += v_intermediate

c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

r_fb_top = R_0805(value="10k")
r_fb_bot = R_0805(value="1k")
v_intermediate += r_fb_top[1]
r_fb_top[2] += u_buck[4]
u_buck[4] += r_fb_bot[1]
r_fb_bot[2] += gnd

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v_intermediate
c_out_buck[2] += gnd

# --- Power Stage 2: TLV1117-33 LDO ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v_intermediate
u_ldo[1] += gnd
u_ldo[2] += vdd_3v3
u_ldo[4] += vdd_3v3

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v_intermediate
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += vdd_3v3
c_out_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24] += vdd_3v3 # VDD_1
mcu[36] += vdd_3v3 # VDD_2
mcu[48] += vdd_3v3 # VDD_3
mcu[9]  += vdd_3v3 # VDDA
mcu[23] += gnd      # VSS_1
mcu[35] += gnd      # VSS_2
mcu[47] += gnd      # VSS_3
mcu[8]  += gnd      # VSSA

# Decoupling for MCU
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd

# Config
mcu[44] += gnd      # BOOT0
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += vdd_3v3 # NRST pull-up

# IO
mcu[10] += temp_adc_net # PA0
mcu[32] += can_rx       # PA11
mcu[33] += can_tx       # PA12

# Mark all other pins NC to satisfy ERC
mcu[1] += NC # VBAT
mcu[2] += NC # PC13
mcu[3] += NC # PC14
mcu[4] += NC # PC15
mcu[5] += NC # PD0
mcu[6] += NC # PD1
mcu[11] += NC # PA1
mcu[12] += NC # PA2
mcu[13] += NC # PA3
mcu[14] += NC # PA4
mcu[15] += NC # PA5
mcu[16] += NC # PA6
mcu[17] += NC # PA7
mcu[18] += NC # PB0
mcu[19] += NC # PB1
mcu[20] += NC # PB2
mcu[21] += NC # PB10
mcu[22] += NC # PB11
mcu[25] += NC # PB12
mcu[26] += NC # PB13
mcu[27] += NC # PB14
mcu[28] += NC # PB15
mcu[29] += NC # PA8
mcu[30] += NC # PA9
mcu[31] += NC # PA10
mcu[34] += NC # PA13
mcu[37] += NC # PA14
mcu[38] += NC # PA15
mcu[39] += NC # PB3
mcu[40] += NC # PB4
mcu[41] += NC # PB5
mcu[42] += NC # PB6
mcu[43] += NC # PB7
mcu[45] += NC # PB8
mcu[46] += NC # PB9

# --- CAN Transceiver: SN65HVD230 ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[8] += gnd       # RS = High speed
can[1] += can_tx    # D (TXD)
can[4] += can_rx    # R (RXD)
can[6] += canl_net  # CANL
can[7] += canh_net  # CANH
can[5] += NC        # VREF

# Decoupling for CAN
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

ERC()
