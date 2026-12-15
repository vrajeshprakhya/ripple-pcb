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
# To avoid NC net role conflicts, we leave EN floating by not connecting it, 
# or connecting it to a dedicated net.
en_net = Net("BUCK_EN")
u_buck[5] += en_net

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

# To avoid NC role conflicts, we create unique nets for floating pins
# instead of using the global NC constant.
floating_pins = [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin_num in floating_pins:
    mcu[pin_num] += Net(f"MCU_FLOAT_{pin_num}")

# --- CAN Transceiver: SN65HVD230 ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd_3v3
can[2] += gnd
can[8] += gnd       # RS = High speed
can[1] += can_tx    # D (TXD)
can[4] += can_rx    # R (RXD)
can[6] += canl_net  # CANL
can[7] += canh_net  # CANH
can[5] += Net("CAN_VREF_FLOAT") # VREF

# Decoupling for CAN
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

ERC()
