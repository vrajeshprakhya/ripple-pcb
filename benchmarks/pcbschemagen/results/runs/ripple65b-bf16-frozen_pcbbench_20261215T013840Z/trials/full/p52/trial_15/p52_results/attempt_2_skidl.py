from skidl import *

# ============================================================
#  Nets
# ============================================================
vin12    = Net("VIN12")
gnd      = Net("GND")
v5       = Net("V5")        # Buck output (~4.4V intermediate)
v33      = Net("V33")       # LDO output 3.3V
canh     = Net("CANH")
canl     = Net("CANL")
temp_adc = Net("TEMP_ADC")
can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")
sw_node  = Net("SW")
fb       = Net("FB")
boot     = Net("BOOT")

# ============================================================
#  Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ============================================================
#  TPS54302 Buck: 12V -> ~4.4V
# ============================================================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd       # GND
u1[2] += sw_node   # SW
u1[3] += vin12     # VIN
u1[4] += fb        # FB
u1[5] += NC        # EN (floating = enabled)
u1[6] += boot      # BOOT

# Buck inductor: SW -> V5
l1 = L_0805(value="10uH")
sw_node += l1[1]
l1[2]    += v5

# Buck input cap (100nF)
c_buck_in = C_0805(value="100nF")
vin12 += c_buck_in[1]
c_buck_in[2] += gnd

# Buck output cap (100nF + 10uF bulk)
c_buck_out = C_0805(value="100nF")
v5 += c_buck_out[1]
c_buck_out[2] += gnd
c_buck_bulk = C_0805(value="10uF")
v5 += c_buck_bulk[1]
c_buck_bulk[2] += gnd

# Bootstrap cap
c_boot = C_0805(value="100nF")
boot += c_boot[1]
c_boot[2] += gnd

# Feedback divider: Vout = 0.8*(1 + R1/R2) = 0.8*(1+100k/22k) ~ 4.44V
r_fb1 = R_0805(value="100k")   # FB -> V5
fb += r_fb1[1]
r_fb1[2] += v5
r_fb2 = R_0805(value="22k")    # FB -> GND
fb += r_fb2[1]
r_fb2[2] += gnd

# TPS54302 decoupling (100nF)
c_u1 = C_0805(value="100nF")
u1[3] += c_u1[1]   # VIN
c_u1[2] += gnd

# ============================================================
#  TLV1117-33 LDO: ~4.4V -> 3.3V
# ============================================================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd       # ADJ/GND
u2[2] += v33       # OUTPUT_1
u2[3] += v5        # INPUT
u2[4] += v33       # OUTPUT_2 (paralleled with OUTPUT_1)

# LDO decoupling
c_u2 = C_0805(value="100nF")
u2[3] += c_u2[1]
c_u2[2] += gnd
c_ldo_bulk = C_0805(value="10uF")
v33 += c_ldo_bulk[1]
c_ldo_bulk[2] += gnd

# ============================================================
#  STM32F103C8T6 MCU
# ============================================================
u3 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power rails
u3[24] += v33      # VDD_1
u3[36] += v33      # VDD_2
u3[48] += v33      # VDD_3
u3[9]  += v33      # VDDA
u3[1]  += v33      # VBAT
u3[23] += gnd      # VSS_1
u3[35] += gnd      # VSS_2
u3[47] += gnd      # VSS_3
u3[8]  += gnd      # VSSA

# 100nF decoupling on every VDD pin
for vdd_pin in (24, 36, 48, 9, 1):
    c = C_0805(value="100nF")
    u3[vdd_pin] += c[1]
    c[2] += gnd

# Reset pull-up (10k to 3.3V)
r_nrst = R_0805(value="10k")
v33 += r_nrst[1]
u3[7] += r_nrst[2]   # NRST

# BOOT0 -> GND (normal boot from Flash)
u3[44] += gnd

# TEMP_ADC output on PA0
u3[10] += temp_adc   # PA0 / ADC_IN0

# CAN interface to MCU
u3[26] += can_tx     # PB13 / CAN_TX
u3[25] += can_rx     # PB12 / CAN_RX

# Debug pins (unused)
u3[34] += NC         # PA13 SWDIO
u3[37] += NC         # PA14 SWCLK

# Oscillator pins (no crystal fitted)
u3[5]  += NC         # PD0-OSC_IN
u3[6]  += NC         # PD1-OSC_OUT
u3[3]  += NC         # PC14-OSC32_IN
u3[4]  += NC         # PC15-OSC32_OUT

# All remaining GPIO pins NC
for pin in (2, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22,
            27, 28, 29, 30, 31, 32, 33, 38, 39, 40, 41, 42, 43, 45, 46):
    u3[pin] += NC

# ============================================================
#  SN65HVD230 CAN transceiver
# ============================================================
u4 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u4[1] += can_tx      # D  (TXD from MCU)
u4[2] += gnd         # GND
u4[3] += v33         # VCC
u4[4] += can_rx      # R  (RXD to MCU)
u4[5] += NC          # VREF (decoupled below)
u4[6] += canl        # CANL
u4[7] += canh        # CANH
u4[8] += gnd         # RS = GND (high-speed mode)

# VREF decoupling
c_vref = C_0805(value="100nF")
u4[5] += c_vref[1]
c_vref[2] += gnd

# SN65HVD230 decoupling (100nF)
c_u4 = C_0805(value="100nF")
u4[3] += c_u4[1]
c_u4[2] += gnd

# CAN bus termination (120 ohm differential)
r_term = R_0805(value="120")
canh += r_term[1]
canl += r_term[2]

ERC()
