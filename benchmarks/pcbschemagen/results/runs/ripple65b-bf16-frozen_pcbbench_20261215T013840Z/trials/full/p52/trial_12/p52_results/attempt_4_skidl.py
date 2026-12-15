from skidl import *

# ==================== NETS ====================
vin12   = Net("VIN12")
gnd     = Net("GND")

# Power rails
v5      = Net("V5")        # TPS54302 output (~4.56V)
vdd33   = Net("VDD33")     # TLV1117-33 output (3.3V)
sw_node = Net("SW")        # TPS54302 switch node
fb      = Net("FB")        # TPS54302 feedback
boot    = Net("BOOT")      # TPS54302 bootstrap

# CAN bus
canh    = Net("CANH")
canl    = Net("CANL")
can_tx  = Net("CAN_TX")
can_rx  = Net("CAN_RX")

# ADC / sensor
temp_adc = Net("TEMP_ADC")

# Debug
swdio   = Net("SWDIO")
swclk   = Net("SWCLK")

# ==================== TEMPLATES ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== TPS54302 BUCK: 12V -> ~4.56V ====================
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[1] += gnd          # GND
buck[2] += sw_node      # SW
buck[3] += vin12        # VIN
buck[4] += fb           # FB
buck[5] += NC           # EN floating = enabled
buck[6] += boot         # BOOT

# Switching inductor SW -> V5
ind1 = L_0805(value="10uH")
ind1[1] += sw_node
ind1[2] += v5

# Bootstrap capacitor (BOOT to SW)
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += sw_node

# Input decoupling
c_vin = C_0805(value="100nF")
c_vin[1] += vin12
c_vin[2] += gnd

# Feedback divider: Vout = 0.8V * (1 + R1/R2)
# R1 = 47k (top), R2 = 10k (bottom) -> 0.8 * 5.7 = 4.56V
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v5    += r_fb1[1]
r_fb1[2] += fb
fb    += r_fb2[1]
r_fb2[2] += gnd

# ==================== TLV1117-33 LDO: 4.56V -> 3.3V ====================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[1] += gnd           # ADJ/GND (fixed 3.3V mode)
ldo[2] += vdd33         # OUTPUT_1
ldo[3] += v5            # INPUT
ldo[4] += vdd33         # OUTPUT_2 (paralleled)

# LDO input/output decoupling
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += v5
c_ldo_in[2] += gnd

c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd33
c_ldo_out[2] += gnd

# ==================== STM32F103C8T6 ====================
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
mcu[9]  += vdd33        # VDDA
mcu[24] += vdd33        # VDD_1
mcu[36] += vdd33        # VDD_2
mcu[48] += vdd33        # VDD_3
mcu[8]  += gnd          # VSSA
mcu[23] += gnd          # VSS_1
mcu[35] += gnd          # VSS_2
mcu[47] += gnd          # VSS_3

# VBAT (pin 1) tied to VDD33 (no battery backup in this design)
mcu[1] += vdd33

# 100nF decoupling per VDD pin
for p in [9, 24, 36, 48]:
    c = C_0805(value="100nF")
    c[1] += vdd33
    c[2] += gnd

# Reset pull-up
r_nrst = R_0805(value="10k")
vdd33 += r_nrst[1]
r_nrst[2] += mcu[7]     # NRST

# Boot from Flash
mcu[44] += gnd          # BOOT0

# CAN interface (PA11 = CAN_RX, PA12 = CAN_TX)
mcu[32] += can_rx       # PA11
mcu[33] += can_tx       # PA12

# Temperature ADC input (PA0 = ADC_IN0)
mcu[10] += temp_adc     # PA0

# SWD debug
mcu[34] += swdio        # PA13
mcu[37] += swclk        # PA14

# Unused GPIO pins -> NC (VBAT already handled above)
unused_pins = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
               21, 22, 25, 26, 27, 28, 29, 30, 31, 38, 39, 40, 41, 42, 43,
               45, 46]
for p in unused_pins:
    mcu[p] += NC

# ==================== SN65HVD230 CAN TRANSCEIVER ====================
can_trx = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trx[1] += can_tx    # D  (TXD from MCU)
can_trx[2] += gnd       # GND
can_trx[3] += vdd33     # VCC
can_trx[4] += can_rx    # R  (RXD to MCU)
can_trx[5] += Net("VREF")  # VCC/2 reference output
can_trx[6] += canl      # CANL
can_trx[7] += canh      # CANH
can_trx[8] += gnd       # RS = GND -> high-speed mode

# VREF decoupling
c_vref = C_0805(value="100nF")
c_vref[1] += can_trx[5]
c_vref[2] += gnd

# CAN transceiver decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd33
c_can[2] += gnd

# CAN 120 ohm bus termination
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

ERC()
