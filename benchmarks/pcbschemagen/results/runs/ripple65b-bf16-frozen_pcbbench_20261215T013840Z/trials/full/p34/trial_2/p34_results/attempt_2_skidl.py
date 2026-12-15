from skidl import *

# ============================================================
# Input nets
# ============================================================
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")
nrst   = Net("NRST")

# ============================================================
# Output interface nets (TIM / CAN / SPI / GPIO)
# ============================================================
tim_ch1  = Net("TIM_CH1")
tim_ch2  = Net("TIM_CH2")
tim_ch3  = Net("TIM_CH3")
tim_ch4  = Net("TIM_CH4")

can_tx   = Net("CAN_TX")
can_rx   = Net("CAN_RX")
can_h    = Net("CANH")
can_l    = Net("CANL")

spi_nss  = Net("SPI_NSS")
spi_sck  = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")

gpio_a   = Net("GPIO_A")
gpio_b   = Net("GPIO_B")

# Debug / internal
swdio    = Net("SWDIO")
swclk    = Net("SWCLK")
vref     = Net("VREF")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MCU: STM32F103C8T6 (LQFP-48)
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---
u1[9]  += vdd3v3   # VDDA
u1[24] += vdd3v3   # VDD_1
u1[36] += vdd3v3   # VDD_2
u1[48] += vdd3v3   # VDD_3
u1[8]  += gnd      # VSSA
u1[23] += gnd      # VSS_1
u1[35] += gnd      # VSS_2
u1[47] += gnd      # VSS_3

# --- Reset ---
u1[7] += nrst      # NRST (active low)

# --- BOOT configuration: boot from Flash ---
u1[44] += gnd      # BOOT0 -> GND
u1[20] += gnd      # BOOT1 (PB2) -> GND

# --- SWD debug ---
u1[34] += swdio    # PA13 = SWDIO
u1[37] += swclk    # PA14 = SWCLK

# --- CAN peripheral (PA11 = CAN_RX, PA12 = CAN_TX) ---
u1[32] += can_rx   # PA11 = CAN_RX
u1[33] += can_tx   # PA12 = CAN_TX

# --- TIM4 outputs ---
u1[42] += tim_ch1  # PB6  = TIM4_CH1
u1[43] += tim_ch2  # PB7  = TIM4_CH2
u1[45] += tim_ch3  # PB8  = TIM4_CH3
u1[46] += tim_ch4  # PB9  = TIM4_CH4

# --- SPI1 ---
u1[14] += spi_nss  # PA4 = SPI1_NSS
u1[15] += spi_sck  # PA5 = SPI1_SCK
u1[16] += spi_miso # PA6 = SPI1_MISO
u1[17] += spi_mosi # PA7 = SPI1_MOSI

# --- GPIO ---
u1[18] += gpio_a   # PB0
u1[19] += gpio_b   # PB1

# --- Unused pins -> NC ---
u1[1]  += NC   # VBAT
u1[2]  += NC   # PC13
u1[3]  += NC   # PC14
u1[4]  += NC   # PC15
u1[5]  += NC   # PD0
u1[6]  += NC   # PD1
u1[10] += NC   # PA0
u1[11] += NC   # PA1
u1[12] += NC   # PA2
u1[13] += NC   # PA3
u1[21] += NC   # PB10
u1[22] += NC   # PB11
u1[25] += NC   # PB12
u1[26] += NC   # PB13
u1[27] += NC   # PB14
u1[28] += NC   # PB15
u1[29] += NC   # PA8
u1[30] += NC   # PA9
u1[31] += NC   # PA10
u1[38] += NC   # PA15
u1[39] += NC   # PB3
u1[40] += NC   # PB4
u1[41] += NC   # PB5

# ============================================================
# Decoupling capacitors (100 nF per VDD pin + 10uF bulk)
# ============================================================
c1 = C_0805(value="100nF"); c1[1] += vdd3v3; c1[2] += gnd   # VDDA
c2 = C_0805(value="100nF"); c2[1] += vdd3v3; c2[2] += gnd   # VDD_1
c3 = C_0805(value="100nF"); c3[1] += vdd3v3; c3[2] += gnd   # VDD_2
c4 = C_0805(value="100nF"); c4[1] += vdd3v3; c4[2] += gnd   # VDD_3
c5 = C_0805(value="10uF");  c5[1] += vdd3v3; c5[2] += gnd   # bulk

# ============================================================
# Reset pull-up: NRST -> 10k -> VDD3V3
# ============================================================
r1 = R_0805(value="10k"); r1[1] += nrst; r1[2] += vdd3v3

# ============================================================
# CAN transceiver: SN65HVD230
# ============================================================
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

u2[1] += can_tx    # D  = TXD from controller
u2[2] += gnd       # GND
u2[3] += vdd3v3    # VCC = 3.3V
u2[4] += can_rx    # R  = RXD to controller
u2[5] += vref      # VREF (VCC/2 reference output)
u2[6] += can_l     # CANL
u2[7] += can_h     # CANH
u2[8] += gnd       # RS -> GND = high-speed mode

# VREF bypass cap
c6 = C_0805(value="100nF"); c6[1] += vref; c6[2] += gnd

# Transceiver decoupling
c7 = C_0805(value="100nF"); c7[1] += vdd3v3; c7[2] += gnd

ERC()
