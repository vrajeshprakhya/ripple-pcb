from skidl import *

# ---------------- Nets ----------------
VDD3V3 = Net("VDD3V3")      # 3.3V input
GND    = Net("GND")         # Ground
NRST   = Net("NRST")        # Reset input

TIM    = Net("TIM")         # Output: TIM1_CH1 (PA8)
CANH   = Net("CANH")        # Output: CAN high
CANL   = Net("CANL")        # Output: CAN low
SPI    = Net("SPI")         # Output: SPI1 (PA4-PA7)
GPIO   = Net("GPIO")        # Output: general GPIO

# Internal / interface nets
CAN_TX   = Net("CAN_TX")    # MCU -> transceiver
CAN_RX   = Net("CAN_RX")    # transceiver -> MCU
SWDIO    = Net("SWDIO")     # SWD data
SWCLK    = Net("SWCLK")     # SWD clock
BOOT0    = Net("BOOT0")     # Boot mode select

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- MCU: STM32F103C8T6 ----------------
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power pins
u1[1]  += VDD3V3            # VBAT
u1[8]  += GND               # VSSA
u1[9]  += VDD3V3            # VDDA
u1[23] += GND               # VSS_1
u1[24] += VDD3V3            # VDD_1
u1[35] += GND               # VSS_2
u1[36] += VDD3V3            # VDD_2
u1[47] += GND               # VSS_3
u1[48] += VDD3V3            # VDD_3

# Reset / Boot
u1[7]  += NRST              # NRST
u1[44] += BOOT0             # BOOT0

# SWD debug
u1[34] += SWDIO             # PA13
u1[37] += SWCLK             # PA14

# CAN (PA11 = RX, PA12 = TX)
u1[32] += CAN_RX            # PA11
u1[33] += CAN_TX            # PA12

# TIM (PA8 = TIM1_CH1)
u1[29] += TIM               # PA8

# SPI1 (PA4..PA7)
u1[14] += SPI               # PA4  SPI1_NSS
u1[15] += SPI               # PA5  SPI1_SCK
u1[16] += SPI               # PA6  SPI1_MISO
u1[17] += SPI               # PA7  SPI1_MOSI

# Remaining GPIO pins
for p in [2,3,4,5,6,10,11,12,13,18,19,20,21,22,25,26,27,28,
          30,31,38,39,40,41,42,43,45,46]:
    u1[p] += GPIO

# ---------------- Decoupling capacitors (100nF per VDD/VSS pair) ----------------
c1 = C_0805(value="100nF"); c1[1] += VDD3V3; c1[2] += GND   # VDDA / VSSA
c2 = C_0805(value="100nF"); c2[1] += VDD3V3; c2[2] += GND   # VDD_1 / VSS_1
c3 = C_0805(value="100nF"); c3[1] += VDD3V3; c3[2] += GND   # VDD_2 / VSS_2
c4 = C_0805(value="100nF"); c4[1] += VDD3V3; c4[2] += GND   # VDD_3 / VSS_3

# ---------------- Reset circuit ----------------
r1 = R_0805(value="10k");  r1[1] += NRST;  r1[2] += VDD3V3  # pull-up
c5 = C_0805(value="100nF"); c5[1] += NRST; c5[2] += GND     # noise filter

# ---------------- BOOT0 pull-down (boot from Flash) ----------------
r2 = R_0805(value="10k");  r2[1] += BOOT0; r2[2] += GND

# ---------------- SWD pull-ups ----------------
r3 = R_0805(value="10k");  r3[1] += SWDIO; r3[2] += VDD3V3
r4 = R_0805(value="10k");  r4[1] += SWCLK; r4[2] += VDD3V3

# ---------------- CAN transceiver: SN65HVD230 ----------------
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u2[1] += CAN_TX             # D  - TXD from controller
u2[2] += GND                # GND
u2[3] += VDD3V3             # VCC (3.3V)
u2[4] += CAN_RX             # R  - RXD to controller
u2[5] += NC                 # VREF (unused)
u2[6] += CANL               # CANL bus low
u2[7] += CANH               # CANH bus high
u2[8] += GND                # RS tied low => high-speed mode

# Transceiver decoupling
c6 = C_0805(value="100nF"); c6[1] += VDD3V3; c6[2] += GND

ERC()
