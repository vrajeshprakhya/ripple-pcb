from skidl import *

# ============================================================
# Nets
# ============================================================
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")
nrst   = Net("NRST")

# --- Output nets ---
can_tx  = Net("CAN_TX")
can_rx  = Net("CAN_RX")
spi_nss = Net("SPI_NSS")
spi_sck = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
tim1_ch1 = Net("TIM1_CH1")
tim4_ch1 = Net("TIM4_CH1")
tim4_ch2 = Net("TIM4_CH2")
tim4_ch3 = Net("TIM4_CH3")
tim4_ch4 = Net("TIM4_CH4")
gpio_pb0  = Net("GPIO_PB0")
gpio_pb1  = Net("GPIO_PB1")
gpio_pb10 = Net("GPIO_PB10")
gpio_pb11 = Net("GPIO_PB11")
gpio_pb12 = Net("GPIO_PB12")
gpio_pb13 = Net("GPIO_PB13")
gpio_pb14 = Net("GPIO_PB14")
gpio_pb15 = Net("GPIO_PB15")
gpio_pc13 = Net("GPIO_PC13")
gpio_pc14 = Net("GPIO_PC14")
gpio_pc15 = Net("GPIO_PC15")
gpio_pd0  = Net("GPIO_PD0")
gpio_pd1  = Net("GPIO_PD1")

# Debug / CAN bus nets
swdio    = Net("SWDIO")
swclk    = Net("SWCLK")
canh     = Net("CANH")
canl     = Net("CANL")
can_vref = Net("CAN_VREF")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# MCU: STM32F103C8T6
# ============================================================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# --- Power pins ---
u1[9]  += vdd3v3    # VDDA
u1[24] += vdd3v3    # VDD_1
u1[36] += vdd3v3    # VDD_2
u1[48] += vdd3v3    # VDD_3
u1[8]  += gnd       # VSSA
u1[23] += gnd       # VSS_1
u1[35] += gnd       # VSS_2
u1[47] += gnd       # VSS_3

# --- Reset ---
u1[7] += nrst       # NRST

# --- BOOT0: pull-down to GND (boot from Flash) ---
u1[44] += Net("BOOT0")
r_boot0 = R_0805(value="10k")
r_boot0[1] += Net("BOOT0")
r_boot0[2] += gnd

# --- BOOT1: pull-up to VDD3V3 (alternate function mode) ---
u1[20] += Net("BOOT1")
r_boot1 = R_0805(value="10k")
r_boot1[1] += Net("BOOT1")
r_boot1[2] += vdd3v3

# --- SWD debug interface ---
u1[34] += swdio     # PA13 / SWDIO
u1[37] += swclk     # PA14 / SWCLK

# --- CAN peripheral ---
u1[32] += can_rx    # PA11 / CAN_RX
u1[33] += can_tx    # PA12 / CAN_TX

# --- SPI1 peripheral ---
u1[14] += spi_nss   # PA4  / SPI1_NSS
u1[15] += spi_sck   # PA5  / SPI1_SCK
u1[16] += spi_miso  # PA6  / SPI1_MISO
u1[17] += spi_mosi  # PA7  / SPI1_MOSI

# --- TIM peripherals ---
u1[29] += tim1_ch1  # PA8  / TIM1_CH1
u1[42] += tim4_ch1  # PB6  / TIM4_CH1
u1[43] += tim4_ch2  # PB7  / TIM4_CH2
u1[45] += tim4_ch3  # PB8  / TIM4_CH3
u1[46] += tim4_ch4  # PB9  / TIM4_CH4

# --- GPIO outputs ---
u1[18] += gpio_pb0    # PB0
u1[19] += gpio_pb1    # PB1
u1[21] += gpio_pb10   # PB10
u1[22] += gpio_pb11   # PB11
u1[25] += gpio_pb12   # PB12
u1[26] += gpio_pb13   # PB13
u1[27] += gpio_pb14   # PB14
u1[28] += gpio_pb15   # PB15
u1[2]  += gpio_pc13   # PC13
u1[3]  += gpio_pc14   # PC14
u1[4]  += gpio_pc15   # PC15
u1[5]  += gpio_pd0    # PD0
u1[6]  += gpio_pd1    # PD1

# --- Unused MCU pins -> NC ---
u1[1]  += NC   # VBAT
u1[10] += NC   # PA0
u1[11] += NC   # PA1
u1[12] += NC   # PA2
u1[13] += NC   # PA3
u1[30] += NC   # PA9
u1[31] += NC   # PA10
u1[38] += NC   # PA15
u1[39] += NC   # PB3
u1[40] += NC   # PB4
u1[41] += NC   # PB5

# ============================================================
# CAN transceiver: SN65HVD230
# ============================================================
can1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can1[3] += vdd3v3   # VCC
can1[2] += gnd      # GND
can1[1] += can_tx   # D  (TXD from MCU)
can1[4] += can_rx   # R  (RXD to MCU)
can1[8] += gnd      # RS -> GND = high-speed mode
can1[7] += canh     # CANH bus
can1[6] += canl     # CANL bus
can1[5] += can_vref # VREF output

# CAN transceiver decoupling (100nF VCC <-> GND)
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd3v3
c_can_dec[2] += gnd

# VREF decoupling
c_can_vref = C_0805(value="100nF")
c_can_vref[1] += can_vref
c_can_vref[2] += gnd

# ============================================================
# Reset circuit: pull-up + RC delay on NRST
# ============================================================
r_nrst = R_0805(value="10k")
r_nrst[1] += nrst
r_nrst[2] += vdd3v3

c_nrst = C_0805(value="100nF")
c_nrst[1] += nrst
c_nrst[2] += gnd

# ============================================================
# Power supply decoupling on MCU (100nF per VDD pin)
# ============================================================
c_vdda = C_0805(value="100nF"); c_vdda[1] += vdd3v3; c_vdda[2] += gnd
c_vdd1 = C_0805(value="100nF"); c_vdd1[1] += vdd3v3; c_vdd1[2] += gnd
c_vdd2 = C_0805(value="100nF"); c_vdd2[1] += vdd3v3; c_vdd2[2] += gnd
c_vdd3 = C_0805(value="100nF"); c_vdd3[1] += vdd3v3; c_vdd3[2] += gnd

# Bulk decoupling capacitor
c_bulk = C_0805(value="10uF")
c_bulk[1] += vdd3v3
c_bulk[2] += gnd

ERC()
