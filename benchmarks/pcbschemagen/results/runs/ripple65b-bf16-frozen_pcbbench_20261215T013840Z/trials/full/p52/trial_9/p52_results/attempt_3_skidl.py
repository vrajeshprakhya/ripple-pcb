from skidl import *

# ===================== Nets =====================
vin12    = Net("VIN12")
gnd      = Net("GND")
v5       = Net("V5")
vdd33    = Net("VDD33")
vsw      = Net("VSW")
vboot    = Net("BOOT")
vfb      = Net("FB")
en_net   = Net("EN")
canh     = Net("CANH")
canl     = Net("CANL")
temp_adc = Net("TEMP_ADC")

# ===================== TPS54302 Buck: 12V -> 5.24V =====================
tps = Part("test", "TPS54302", footprint="test:TPS54302")
tps[1] += gnd           # GND
tps[2] += vsw           # SW
tps[3] += vin12         # VIN
tps[4] += vfb           # FB
tps[5] += en_net        # EN
tps[6] += vboot         # BOOT

# Feedback divider: Vout = 0.8*(1 + 100k/18k) ~= 5.24V
r_fb1 = Part("test", "R", value="100k", footprint="test:R_0805")
r_fb2 = Part("test", "R", value="18k",  footprint="test:R_0805")
vfb    += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd

# EN divider: 22k / 10k from V5 -> ~1.64V (above 1.3V threshold)
r_en1 = Part("test", "R", value="22k", footprint="test:R_0805")
r_en2 = Part("test", "R", value="10k", footprint="test:R_0805")
v5     += r_en1[1]
r_en1[2] += en_net
en_net += r_en2[1]
r_en2[2] += gnd

# Buck inductor SW -> GND
l_buck = Part("test", "L", value="10u", footprint="test:L_0805")
vsw  += l_buck[1]
l_buck[2] += gnd

# Bootstrap capacitor (BOOT to SW)
c_boot = Part("test", "C", value="100nF", footprint="test:C_0805")
vboot += c_boot[1]
c_boot[2] += vsw

# Input bulk + decoupling
c_in1 = Part("test", "C", value="10u",   footprint="test:C_0805")
vin12 += c_in1[1]
c_in1[2] += gnd
c_in2 = Part("test", "C", value="100nF", footprint="test:C_0805")
vin12 += c_in2[1]
c_in2[2] += gnd
c_tps = Part("test", "C", value="100nF", footprint="test:C_0805")  # IC decoupling
vin12 += c_tps[1]
c_tps[2] += gnd

# Output bulk filtering
c_out1 = Part("test", "C", value="10u",   footprint="test:C_0805")
v5     += c_out1[1]
c_out1[2] += gnd
c_out2 = Part("test", "C", value="100nF", footprint="test:C_0805")
v5     += c_out2[1]
c_out2[2] += gnd

# ===================== TLV1117-33 LDO: 5.24V -> 3.3V =====================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[1] += gnd        # ADJ/GND (fixed 3.3V mode)
ldo[2] += vdd33      # OUTPUT_1
ldo[3] += v5         # INPUT
ldo[4] += vdd33      # OUTPUT_2 (paralleled)

# LDO input decoupling + output filtering
c_ldo_in = Part("test", "C", value="100nF", footprint="test:C_0805")
v5       += c_ldo_in[1]
c_ldo_in[2] += gnd
c_ldo_out1 = Part("test", "C", value="10u",   footprint="test:C_0805")
vdd33      += c_ldo_out1[1]
c_ldo_out1[2] += gnd
c_ldo_out2 = Part("test", "C", value="100nF", footprint="test:C_0805")
vdd33      += c_ldo_out2[1]
c_ldo_out2[2] += gnd

# ===================== STM32F103C8T6 =====================
stm = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
stm[9]  += vdd33   # VDDA
stm[24] += vdd33   # VDD_1
stm[36] += vdd33   # VDD_2
stm[48] += vdd33   # VDD_3
stm[8]  += gnd     # VSSA
stm[23] += gnd     # VSS_1
stm[35] += gnd     # VSS_2
stm[47] += gnd     # VSS_3

# NRST pull-up to VDD33
r_nrst = Part("test", "R", value="10k", footprint="test:R_0805")
vdd33  += r_nrst[1]
r_nrst[2] += stm[7]

# BOOT0 pull-down to GND (normal boot from Flash)
r_boot0 = Part("test", "R", value="10k", footprint="test:R_0805")
r_boot0[1] += stm[44]
r_boot0[2] += gnd

# MCU decoupling (100nF each)
c_stm1 = Part("test", "C", value="100nF", footprint="test:C_0805")
vdd33  += c_stm1[1]
c_stm1[2] += gnd
c_stm2 = Part("test", "C", value="100nF", footprint="test:C_0805")
vdd33  += c_stm2[1]
c_stm2[2] += gnd

# ===================== CAN Transceiver (SN65HVD230) =====================
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += stm[33]   # D (TXD) <- PA12
can[2] += gnd       # GND
can[3] += vdd33     # VCC
can[4] += stm[32]   # R (RXD) -> PA11
can[5] += NC        # VREF (unused)
can[6] += canl      # CANL out
can[7] += canh      # CANH out
can[8] += gnd       # RS tied to GND -> high-speed mode

# CAN transceiver decoupling
c_can = Part("test", "C", value="100nF", footprint="test:C_0805")
vdd33 += c_can[1]
c_can[2] += gnd

# ===================== TEMP_ADC Front-End =====================
# Analog temperature signal into STM32 ADC channel PA0 (ADC_IN0)
temp_adc += stm[10]

ERC()
