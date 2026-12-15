from skidl import *

# ============================================================
# Nets
# ============================================================
vdd  = Net("VDD3V3")     # 3.3V input supply
gnd  = Net("GND")        # ground
nrst = Net("NRST")       # reset input

# Internal CAN single-ended signals
can_rx = Net("CAN_RX")
can_tx = Net("CAN_TX")

# Output interface nets
tim  = Net("TIM")        # TIM4_CH1 (PB6)
can  = Net("CAN")        # CANH bus line
canl = Net("CANL")       # CANL bus line
spi  = Net("SPI")        # SPI1_SCK (PA5)
gpio = Net("GPIO")       # PB0

# SWD debug interface nets
swdio = Net("SWDIO")     # PA13
swclk = Net("SWCLK")     # PA14

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# STM32F103C8T6 MCU
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power supply pins (all VDD -> VDD3V3, all VSS -> GND) ---
u1[1]  += vdd    # VBAT  (backup supply)
u1[8]  += gnd    # VSSA  (analog ground)
u1[9]  += vdd    # VDDA  (analog supply)
u1[23] += gnd    # VSS_1 (digital ground 1)
u1[24] += vdd    # VDD_1 (digital supply 1)
u1[35] += gnd    # VSS_2 (digital ground 2)
u1[36] += vdd    # VDD_2 (digital supply 2)
u1[47] += gnd    # VSS_3 (digital ground 3)
u1[48] += vdd    # VDD_3 (digital supply 3)

# --- Reset circuit: 10k pull-up on NRST ---
r1 = R_0805(value="10k")
u1[7] += nrst          # NRST pin
nrst  += r1[1]         # pull-up top
r1[2] += vdd           # pull-up to 3.3V

# --- Boot configuration: BOOT0 and BOOT1 tied low (boot from Flash) ---
u1[44] += gnd          # BOOT0
u1[20] += gnd          # PB2 / BOOT1

# --- SWD debug interface ---
u1[34] += swdio        # PA13 / SWDIO
u1[37] += swclk        # PA14 / SWCLK

# --- CAN1 peripheral (PA11 = CAN_RX, PA12 = CAN_TX) ---
u1[32] += can_rx       # PA11 / CAN_RX
u1[33] += can_tx       # PA12 / CAN_TX

# --- Output interface pins ---
u1[42] += tim          # PB6  / TIM4_CH1
u1[15] += spi          # PA5  / SPI1_SCK
u1[18] += gpio         # PB0  / GPIO

# --- Unused MCU pins marked NC ---
for p in [2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 16, 17, 19, 21, 22,
          25, 26, 27, 28, 29, 30, 31, 38, 39, 40, 41, 43, 45, 46]:
    u1[p] += NC

# ============================================================
# CAN transceiver SN65HVD230
# ============================================================
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

u2[1] += can_tx        # D   - TXD from controller
u2[2] += gnd           # GND
u2[3] += vdd           # VCC (3.3V)
u2[4] += can_rx        # R   - RXD to controller
u2[5] += NC            # VREF (unused)
u2[6] += canl          # CANL bus low line
u2[7] += can           # CANH bus high line
u2[8] += gnd           # RS  - tie to GND for high-speed mode

# ============================================================
# Decoupling capacitors
# ============================================================
# 100nF decoupling for each STM32 VDD pin
c1 = C_0805(value="100nF"); c1[1] += vdd; c1[2] += gnd   # VDDA
c2 = C_0805(value="100nF"); c2[1] += vdd; c2[2] += gnd   # VDD_1
c3 = C_0805(value="100nF"); c3[1] += vdd; c3[2] += gnd   # VDD_2
c4 = C_0805(value="100nF"); c4[1] += vdd; c4[2] += gnd   # VDD_3

# 100nF decoupling for CAN transceiver
c5 = C_0805(value="100nF"); c5[1] += vdd; c5[2] += gnd

# 10uF bulk capacitor on input rail
c6 = C_0805(value="10uF"); c6[1] += vdd; c6[2] += gnd

ERC()
