from skidl import *

# ==================== NETS ====================
vin12    = Net("VIN12")
gnd      = Net("GND")
v5       = Net("V5")
v33      = Net("V33")
sw       = Net("SW")
fb       = Net("FB")
boot     = Net("BOOT")
canh     = Net("CANH")
canl     = Net("CANL")
temp_adc = Net("TEMP_ADC")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")

# ==================== TEMPLATES ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== TPS54302 BUCK (12V -> ~4.56V) ====================
tps = Part("test", "TPS54302", footprint="test:TPS54302")
tps[3] += vin12      # VIN
tps[1] += gnd        # GND
tps[2] += sw         # SW
tps[4] += fb         # FB
tps[5] += NC         # EN floating = enabled
tps[6] += boot       # BOOT

# Switching inductor: SW -> V5
l_buck = L_0805(value="10uH")
sw += l_buck[1]
l_buck[2] += v5

# Feedback divider: Vout = 0.8*(1+R1/R2) = 0.8*(1+47/10) = 4.56V
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v5 += r_fb1[1]
r_fb1[2] += fb
fb += r_fb2[1]
r_fb2[2] += gnd

# Bootstrap capacitor (BOOT to SW)
c_boot = C_0805(value="100nF")
boot += c_boot[1]
c_boot[2] += sw

# Input decoupling on VIN12
c_vin = C_0805(value="100nF")
vin12 += c_vin[1]
c_vin[2] += gnd

# ==================== TLV1117-33 LDO (V5 -> 3.3V) ====================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += v5         # INPUT
ldo[1] += gnd        # ADJ/GND (fixed 3.3V mode)
ldo[2] += v33        # OUTPUT_1
ldo[4] += v33        # OUTPUT_2 (paralleled)

# LDO decoupling
c_ldo_in = C_0805(value="100nF")
v5 += c_ldo_in[1]
c_ldo_in[2] += gnd

c_ldo_out = C_0805(value="100nF")
v33 += c_ldo_out[1]
c_ldo_out[2] += gnd

# ==================== STM32F103C8T6 ====================
stm = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
stm[1]  += v33   # VBAT
stm[9]  += v33   # VDDA
stm[24] += v33   # VDD_1
stm[36] += v33   # VDD_2
stm[48] += v33   # VDD_3
stm[8]  += gnd   # VSSA
stm[23] += gnd   # VSS_1
stm[35] += gnd   # VSS_2
stm[47] += gnd   # VSS_3

# 100nF decoupling on every VDD pin
for i in range(5):
    c = C_0805(value="100nF")
    v33 += c[1]
    c[2] += gnd

# Reset pull-up
r_nrst = R_0805(value="10k")
v33 += r_nrst[1]
r_nrst[2] += stm[7]

# BOOT0 -> GND (normal boot from Flash)
stm[44] += gnd

# CAN interface (PB13 = TX, PB12 = RX)
stm[26] += can_tx    # PB13 / CAN_TX
stm[25] += can_rx    # PB12 / CAN_RX

# Temperature ADC input (PA0)
stm[10] += temp_adc  # PA0 / ADC_IN0

# NC pins on STM32 (unused GPIO / oscillator pins)
for p in [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
          21, 22, 27, 28, 29, 30, 31, 32, 33, 34, 37, 38, 39, 40,
          41, 42, 43, 45, 46]:
    stm[p] += NC

# ==================== SN65HVD230 CAN TRANSCEIVER ====================
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[1] += can_tx     # D (TXD from controller)
can[2] += gnd        # GND
can[3] += v33        # VCC
can[4] += can_rx     # R (RXD to controller)
can[5] += Net("VREF")  # VREF (bypassed)
can[6] += canl       # CANL
can[7] += canh       # CANH
can[8] += gnd        # RS (GND = high-speed mode)

# CAN transceiver decoupling
c_can_vcc = C_0805(value="100nF")
can[3] += c_can_vcc[1]
c_can_vcc[2] += gnd

c_can_vref = C_0805(value="100nF")
can[5] += c_can_vref[1]
c_can_vref[2] += gnd

# ==================== TEMP SENSOR DIVIDER ====================
r_temp1 = R_0805(value="10k")
r_temp2 = R_0805(value="10k")
v33 += r_temp1[1]
r_temp1[2] += temp_adc
temp_adc += r_temp2[1]
r_temp2[2] += gnd

ERC()
