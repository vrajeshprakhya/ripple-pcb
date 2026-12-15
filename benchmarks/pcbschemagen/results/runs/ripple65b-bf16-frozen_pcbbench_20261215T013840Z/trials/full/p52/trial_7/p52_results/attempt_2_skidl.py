from skidl import *

# ==================== NETS ====================
vin12    = Net("VIN12")
gnd      = Net("GND")
v5       = Net("V5")        # Buck output (~4.4V)
vdd      = Net("VDD")       # 3.3V rail
vsw      = Net("VSW")       # Buck switch node
fb       = Net("FB")        # Buck feedback
en       = Net("EN")        # Buck enable
boot     = Net("BOOT")      # Buck bootstrap
canh     = Net("CANH")
canl     = Net("CANL")
temp_adc = Net("TEMP_ADC")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")
vref     = Net("VREF")

# ==================== TEMPLATES ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== TPS54302 BUCK ====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += vsw          # SW
u1[3] += vin12        # VIN
u1[4] += fb           # FB
u1[5] += en           # EN
u1[6] += boot         # BOOT

# Buck inductor: SW -> L -> V5
l1 = L_0805(value="10uH")
u1[2] += l1[1]
l1[2] += v5

# Feedback divider: V5 -> R1 -> FB -> R2 -> GND
# Vout = 0.8 * (1 + R1/R2); R1=100k, R2=22k -> ~4.44V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="22k")
v5   += r_fb1[1]
r_fb1[2] += fb
fb   += r_fb2[1]
r_fb2[2] += gnd

# EN divider: VIN12 -> 100k -> EN -> 47k -> GND  (V_EN ~3.84V)
r_en1 = R_0805(value="100k")
r_en2 = R_0805(value="47k")
vin12 += r_en1[1]
r_en1[2] += en
en   += r_en2[1]
r_en2[2] += gnd

# Bootstrap cap: BOOT -> 100nF -> SW
c_boot = C_0805(value="100nF")
u1[6] += c_boot[1]
vsw   += c_boot[2]

# Buck output caps
c_v5_bulk = C_0805(value="10uF")
v5  += c_v5_bulk[1]
gnd += c_v5_bulk[2]
c_v5_hf = C_0805(value="100nF")
v5  += c_v5_hf[1]
gnd += c_v5_hf[2]

# Buck input cap
c_vin = C_0805(value="100nF")
vin12 += c_vin[1]
gnd   += c_vin[2]

# Buck decoupling (VIN to GND)
c_buck_dec = C_0805(value="100nF")
vin12 += c_buck_dec[1]
gnd   += c_buck_dec[2]

# ==================== TLV1117-33 LDO ====================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd          # ADJ/GND
u2[2] += vdd          # OUTPUT_1
u2[3] += v5           # INPUT
u2[4] += vdd          # OUTPUT_2

# LDO input/output caps
c_ldo_in = C_0805(value="100nF")
v5  += c_ldo_in[1]
gnd += c_ldo_in[2]
c_ldo_bulk = C_0805(value="10uF")
vdd  += c_ldo_bulk[1]
gnd  += c_ldo_bulk[2]
c_ldo_hf = C_0805(value="100nF")
vdd  += c_ldo_hf[1]
gnd  += c_ldo_hf[2]

# LDO decoupling (V5 to GND)
c_ldo_dec = C_0805(value="100nF")
v5  += c_ldo_dec[1]
gnd += c_ldo_dec[2]

# ==================== SN65HVD230 CAN TRANSCEIVER ====================
u3 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u3[1] += can_tx       # D (TXD from MCU)
u3[2] += gnd          # GND
u3[3] += vdd          # VCC
u3[4] += can_rx       # R (RXD to MCU)
u3[5] += vref         # VREF (left as net, unused elsewhere)
u3[6] += canl         # CANL
u3[7] += canh         # CANH
u3[8] += gnd          # RS -> GND (high-speed mode)

# CAN transceiver decoupling
c_can = C_0805(value="100nF")
vdd += c_can[1]
gnd += c_can[2]

# CAN bus termination 120 ohm
r_term = R_0805(value="120")
canh += r_term[1]
canl += r_term[2]

# ==================== STM32F103C8T6 MCU ====================
u4 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
u4[1]  += vdd         # VBAT
u4[8]  += gnd         # VSSA
u4[9]  += vdd         # VDDA
u4[23] += gnd         # VSS_1
u4[24] += vdd         # VDD_1
u4[35] += gnd         # VSS_2
u4[36] += vdd         # VDD_2
u4[47] += gnd         # VSS_3
u4[48] += vdd         # VDD_3

# Reset pull-up
r_nrst = R_0805(value="10k")
vdd    += r_nrst[1]
u4[7]  += r_nrst[2]   # NRST

# BOOT0 -> GND (boot from Flash)
u4[44] += gnd

# CAN interface: PA11 = CAN_RX, PA12 = CAN_TX
u4[32] += u3[4]       # PA11 -> CAN RXD
u4[33] += u3[1]       # PA12 -> CAN TXD

# TEMP_ADC exposed on PA0 (ADC_IN0)
u4[10] += temp_adc

# Unused MCU pins -> NC
nc_pins = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22,
           25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for p in nc_pins:
    u4[p] += NC

# MCU decoupling caps (4x 100nF)
for i in range(4):
    c = C_0805(value="100nF")
    vdd += c[1]
    gnd += c[2]

ERC()
