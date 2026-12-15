from skidl import *

# ==================== Nets ====================
vin12    = Net("VIN12")
gnd      = Net("GND")
v5       = Net("V5")
v33      = Net("V33")
sw       = Net("SW")
fb       = Net("FB")
boot     = Net("BOOT")
en       = Net("EN")
vref     = Net("VREF")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")
canh     = Net("CANH")
canl     = Net("CANL")
temp_adc = Net("TEMP_ADC")
nrst     = Net("NRST")

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== TPS54302 Buck (12V -> 5V) ====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[2] += sw         # SW
u1[3] += vin12      # VIN
u1[4] += fb         # FB
u1[5] += en         # EN
u1[6] += boot       # BOOT

# EN divider: VIN12 -> 100k -> EN -> 100k -> GND  (EN ~ 6V > 1.30V)
r_en1 = R_0805(value="100k")
r_en2 = R_0805(value="100k")
vin12 += r_en1[1]
r_en1[2] += en
en += r_en2[1]
r_en2[2] += gnd

# FB divider: VOUT = 0.925*(1+R1/R2) ; R1=100k, R2=22k -> ~5.13V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="22k")
fb += r_fb1[1]
r_fb1[2] += v5
v5 += r_fb2[1]
r_fb2[2] += gnd

# Buck inductor: SW -> 10uH -> V5
l1 = L_0805(value="10uH")
sw += l1[1]
l1[2] += v5

# Bootstrap cap: BOOT <-> SW
c_boot = C_0805(value="100nF")
boot += c_boot[1]
sw   += c_boot[2]

# Buck output bulk cap
c_v5 = C_0805(value="100uF")
v5 += c_v5[1]
gnd += c_v5[2]

# Buck input decoupling
c_vin = C_0805(value="100nF")
vin12 += c_vin[1]
gnd   += c_vin[2]

# ==================== TLV1117-33 LDO (5V -> 3.3V) ====================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd        # ADJ/GND
u2[2] += v33        # OUTPUT_1
u2[3] += v5         # INPUT
u2[4] += v33        # OUTPUT_2

# LDO input decoupling
c_v5b = C_0805(value="100nF")
v5 += c_v5b[1]
gnd += c_v5b[2]

# LDO output decoupling
c_v33 = C_0805(value="100nF")
v33 += c_v33[1]
gnd += c_v33[2]

# ==================== STM32F103C8T6 ====================
u3 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Digital supplies
u3[24] += v33       # VDD_1
u3[36] += v33       # VDD_2
u3[48] += v33       # VDD_3
u3[23] += gnd       # VSS_1
u3[35] += gnd       # VSS_2
u3[47] += gnd       # VSS_3

# Analog supply
u3[9]  += v33       # VDDA
u3[8]  += gnd       # VSSA

# Backup supply
u3[1]  += v33       # VBAT

# Reset pull-up
r_nrst = R_0805(value="10k")
v33 += r_nrst[1]
r_nrst[2] += nrst
u3[7] += nrst       # NRST

# Boot mode: normal (from Flash)
u3[44] += gnd       # BOOT0

# CAN interface pins
u3[26] += can_tx    # PB13 = CAN_TX
u3[25] += can_rx    # PB12 = CAN_RX

# ADC input for temperature
u3[10] += temp_adc  # PA0 = ADC_IN0

# Unused pins -> NC
u3[2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,21,22,27,28,29,30,31,32,33,34,37,38,39,40,41,42,43,45,46] += NC

# STM32 decoupling (4x 100nF across VDD pins)
for i in range(4):
    c = C_0805(value="100nF")
    v33 += c[1]
    gnd += c[2]

# ==================== SN65HVD230 CAN Transceiver ====================
u4 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u4[1] += can_tx     # D  (TXD from controller)
u4[2] += gnd        # GND
u4[3] += v33        # VCC
u4[4] += can_rx     # R  (RXD to controller)
u4[5] += vref       # VREF
u4[6] += canl       # CANL
u4[7] += canh       # CANH
u4[8] += gnd        # RS -> GND (high-speed mode)

# CAN transceiver decoupling
c_can = C_0805(value="100nF")
v33 += c_can[1]
gnd += c_can[2]

# VREF = VCC/2 divider
r_vref1 = R_0805(value="10k")
r_vref2 = R_0805(value="10k")
v33 += r_vref1[1]
r_vref1[2] += vref
vref += r_vref2[1]
r_vref2[2] += gnd

# ==================== TEMP_ADC Sensor (divider) ====================
r_temp1 = R_0805(value="10k")
r_temp2 = R_0805(value="10k")
v33 += r_temp1[1]
r_temp1[2] += temp_adc
temp_adc += r_temp2[1]
r_temp2[2] += gnd

ERC()
