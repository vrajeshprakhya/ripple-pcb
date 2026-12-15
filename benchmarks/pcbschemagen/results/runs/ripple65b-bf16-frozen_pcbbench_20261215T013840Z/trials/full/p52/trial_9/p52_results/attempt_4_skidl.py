from skidl import *

# ==================== NETS ====================
vin12     = Net("VIN12")
gnd       = Net("GND")
v5        = Net("V5")        # buck output ~5.24V
vdd33     = Net("VDD33")     # 3.3V rail
sw        = Net("SW")        # buck switch node
canh      = Net("CANH")
canl      = Net("CANL")
temp_adc  = Net("TEMP_ADC")

# ==================== TEMPLATES ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== PASSIVES (defined BEFORE use) ====================
# Buck feedback divider: 100k top / 18k bottom -> ~5.24V
r_fb_top = R_0805(value="100k")
r_fb_bot = R_0805(value="18k")

# Buck EN divider: 100k / 22k from 12V -> 2.16V at EN
r_en_top = R_0805(value="100k")
r_en_bot = R_0805(value="22k")

# Buck inductor
l1 = L_0805(value="10uH")

# Bootstrap cap
c_boot = C_0805(value="100nF")

# Buck input/output filtering
c_buck_in   = C_0805(value="10uF")
c_buck_in2  = C_0805(value="100nF")
c_buck_out  = C_0805(value="10uF")
c_buck_out2 = C_0805(value="100nF")

# LDO filtering
c_ldo_in   = C_0805(value="100nF")
c_ldo_out  = C_0805(value="100nF")
c_ldo_bulk = C_0805(value="10uF")

# MCU reset/boot
r_nrst = R_0805(value="10k")
r_boot = R_0805(value="10k")

# MCU decoupling
c_mcu = C_0805(value="100nF")

# CAN decoupling + VREF
c_can  = C_0805(value="100nF")
c_vref = C_0805(value="100nF")

# AD8495 decoupling
c_adc = C_0805(value="100nF")

# ==================== BUCK: TPS54302 (12V -> 5.24V) ====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd                 # GND
u1[2] += sw                  # SW
u1[3] += vin12               # VIN
u1[4] += r_fb_bot[1]         # FB
u1[5] += r_en_bot[1]         # EN
u1[6] += c_boot[1]           # BOOT

# Feedback divider
r_fb_top[1] += v5
r_fb_top[2] += u1[4]
r_fb_bot[2] += gnd

# EN divider
r_en_top[1] += vin12
r_en_top[2] += u1[5]
r_en_bot[2] += gnd

# Buck inductor: SW -> GND
l1[1] += sw
l1[2] += gnd

# Bootstrap cap: BOOT -> SW
c_boot[2] += sw

# Buck input/output filtering
c_buck_in[1]  += vin12;  c_buck_in[2]  += gnd
c_buck_in2[1] += vin12;  c_buck_in2[2] += gnd
c_buck_out[1] += v5;     c_buck_out[2] += gnd
c_buck_out2[1] += v5;    c_buck_out2[2] += gnd

# ==================== LDO: TLV1117-33 (5.24V -> 3.3V) ====================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd                 # ADJ/GND -> GND (fixed 3.3V)
u2[2] += vdd33               # OUTPUT_1
u2[3] += v5                  # INPUT
u2[4] += vdd33               # OUTPUT_2 (paralleled)

c_ldo_in[1]  += v5;    c_ldo_in[2]  += gnd
c_ldo_out[1] += vdd33; c_ldo_out[2] += gnd
c_ldo_bulk[1] += vdd33;c_ldo_bulk[2] += gnd

# ==================== MCU: STM32F103C8T6 ====================
u3 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Reset + boot
u3[7]  += r_nrst[1]          # NRST pull-up
u3[44] += r_boot[1]          # BOOT0 pull-down
r_nrst[2] += vdd33
r_boot[2] += gnd

# Power pins
u3[9]  += vdd33              # VDDA
u3[24] += vdd33              # VDD_1
u3[36] += vdd33              # VDD_2
u3[48] += vdd33              # VDD_3
u3[8]  += gnd                # VSSA
u3[23] += gnd                # VSS_1
u3[35] += gnd                # VSS_2
u3[47] += gnd                # VSS_3

# CAN interface (PB13=pin26 TX, PB12=pin25 RX)
u3[26] += u4[1]              # PB13 -> CAN TXD
u3[25] += u4[4]              # PB12 <- CAN RXD

# TEMP_ADC output via DAC (PA4 = pin 14)
u3[14] += temp_adc

# ADC input from temperature sensor (PA0 = pin 10)
u3[10] += u5[6]

# MCU decoupling
c_mcu[1] += vdd33
c_mcu[2] += gnd

# ==================== CAN PHY: SN65HVD230 ====================
u4 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u4[1] += u3[26]              # D  <- MCU TX
u4[2] += gnd                 # GND
u4[3] += vdd33               # VCC
u4[4] += u3[25]              # R  -> MCU RX
u4[5] += c_vref[1]           # VREF
u4[6] += canl                # CANL
u4[7] += canh                # CANH
u4[8] += gnd                 # RS -> GND (high-speed mode)

c_vref[2] += gnd

# CAN decoupling
c_can[1] += vdd33
c_can[2] += gnd

# ==================== TEMP SENSOR: AD8495 ====================
u5 = Part("test", "AD8495", footprint="test:AD8495")
u5[1] += NC                  # -IN (thermocouple -, no sensor attached)
u5[2] += gnd                 # REF -> GND
u5[3] += gnd                 # -Vs
u5[4] += NC                  # NC
u5[5] += u5[6]               # SENSE -> OUT (normal operation)
u5[6] += temp_adc            # OUT -> TEMP_ADC
u5[7] += vdd33               # +Vs
u5[8] += NC                  # +IN (thermocouple +, no sensor attached)

# AD8495 decoupling
c_adc[1] += vdd33
c_adc[2] += gnd

ERC()
