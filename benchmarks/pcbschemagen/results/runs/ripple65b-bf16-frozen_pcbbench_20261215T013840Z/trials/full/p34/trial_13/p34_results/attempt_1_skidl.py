from skidl import *

# ============================================================
#  Input / Output Nets
# ============================================================
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")
nrst   = Net("NRST")

# Outputs
tim     = Net("TIM")
canh    = Net("CANH")
canl    = Net("CANL")
spi_sck = Net("SPI_SCK")
spi_miso= Net("SPI_MISO")
spi_mosi= Net("SPI_MOSI")
spi_nss = Net("SPI_NSS")
gpio    = Net("GPIO")
swdio   = Net("SWDIO")
swclk   = Net("SWCLK")

# Internal nets
can_tx  = Net("CAN_TX")
can_rx  = Net("CAN_RX")
vref    = Net("VREF")

# ============================================================
#  Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
#  MCU: STM32F103C8T6
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# ---- Power rails ----
u1[1]  += vdd3v3    # VBAT
u1[8]  += gnd       # VSSA
u1[9]  += vdd3v3    # VDDA
u1[23] += gnd       # VSS_1
u1[24] += vdd3v3    # VDD_1
u1[35] += gnd       # VSS_2
u1[36] += vdd3v3    # VDD_2
u1[47] += gnd       # VSS_3
u1[48] += vdd3v3    # VDD_3

# ---- 100nF decoupling on every VDD pin ----
c1 = C_0805(value="100nF"); c1[1] += u1[9];  c1[2] += gnd
c2 = C_0805(value="100nF"); c2[1] += u1[24]; c2[2] += gnd
c3 = C_0805(value="100nF"); c3[1] += u1[36]; c3[2] += gnd
c4 = C_0805(value="100nF"); c4[1] += u1[48]; c4[2] += gnd

# ---- Reset circuit: 10k pull-up + 100nF debounce ----
u1[7] += nrst
r1 = R_0805(value="10k");  r1[1] += nrst;  r1[2] += vdd3v3
c5 = C_0805(value="100nF"); c5[1] += nrst;  c5[2] += gnd

# ---- BOOT0 -> GND (boot from Flash) ----
r2 = R_0805(value="10k"); r2[1] += u1[44]; r2[2] += gnd

# ---- SWD debug interface ----
u1[34] += swdio     # PA13 / SWDIO
u1[37] += swclk     # PA14 / SWCLK

# ---- CAN peripheral pins ----
u1[25] += can_rx    # PB12 / CAN_RX
u1[26] += can_tx    # PB13 / CAN_TX

# ---- SPI1 ----
u1[15] += spi_sck   # PA5  / SPI1_SCK
u1[16] += spi_miso  # PA6  / SPI1_MISO
u1[17] += spi_mosi  # PA7  / SPI1_MOSI
u1[14] += spi_nss   # PA4  / SPI1_NSS

# ---- TIM1_CH1 ----
u1[29] += tim       # PA8  / TIM1_CH1

# ---- GPIO outputs ----
u1[2]  += gpio      # PC13
u1[3]  += gpio      # PC14
u1[4]  += gpio      # PC15
u1[10] += gpio      # PA0
u1[11] += gpio      # PA1
u1[12] += gpio      # PA2
u1[13] += gpio      # PA3
u1[18] += gpio      # PB0
u1[19] += gpio      # PB1
u1[20] += gpio      # PB2
u1[21] += gpio      # PB10
u1[22] += gpio      # PB11
u1[27] += gpio      # PB14
u1[28] += gpio      # PB15
u1[30] += gpio      # PA9
u1[31] += gpio      # PA10
u1[32] += gpio      # PA11
u1[33] += gpio      # PA12
u1[38] += gpio      # PA15
u1[39] += gpio      # PB3
u1[40] += gpio      # PB4
u1[41] += gpio      # PB5
u1[42] += gpio      # PB6
u1[43] += gpio      # PB7
u1[45] += gpio      # PB8
u1[46] += gpio      # PB9

# ---- Unused pins ----
u1[5]  += NC        # PD0 / OSC_IN  (no external crystal)
u1[6]  += NC        # PD1 / OSC_OUT (no external crystal)

# ============================================================
#  CAN transceiver: SN65HVD230
# ============================================================
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

u2[1] += can_tx     # D  - TXD input from controller
u2[2] += gnd        # GND
u2[3] += vdd3v3     # VCC
u2[4] += can_rx     # R  - RXD output to controller
u2[5] += vref       # VREF (VCC/2)
u2[6] += canl       # CANL bus low
u2[7] += canh       # CANH bus high
u2[8] += gnd        # RS = GND -> high-speed mode

# ---- Transceiver decoupling + VREF bypass ----
c6 = C_0805(value="100nF"); c6[1] += u2[3]; c6[2] += gnd
c7 = C_0805(value="100nF"); c7[1] += u2[5]; c7[2] += gnd

ERC()
