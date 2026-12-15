from skidl import *

# ===================== Nets =====================
vdd3v3 = Net("VDD3V3")
gnd    = Net("GND")

# Signal nets (outputs)
uart_tx  = Net("UART_TX")
uart_rx  = Net("UART_RX")
swd      = Net("SWD")
swclk    = Net("SWCLK")
spi_nss  = Net("SPI_NSS")
spi_sck  = Net("SPI_SCK")
spi_miso = Net("SPI_MISO")
spi_mosi = Net("SPI_MOSI")
gpio1    = Net("GPIO1")

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== MCU =====================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power / ground pins
u1[1]  += vdd3v3     # VBAT
u1[8]  += gnd        # VSSA
u1[9]  += vdd3v3     # VDDA
u1[20] += gnd        # PB2 / BOOT1  -> GND (boot from Flash)
u1[23] += gnd        # VSS_1
u1[24] += vdd3v3     # VDD_1
u1[35] += gnd        # VSS_2
u1[36] += vdd3v3     # VDD_2
u1[44] += gnd        # BOOT0       -> GND (boot from Flash)
u1[47] += gnd        # VSS_3
u1[48] += vdd3v3     # VDD_3

# ---- Decoupling: one 100nF per VDD/VSS supply pair ----
c_vdda = C_0805(value="100nF")
c_vdda[1] += u1[9]
c_vdda[2] += gnd

c_vdd1 = C_0805(value="100nF")
c_vdd1[1] += u1[24]
c_vdd1[2] += gnd

c_vdd2 = C_0805(value="100nF")
c_vdd2[1] += u1[36]
c_vdd2[2] += gnd

c_vdd3 = C_0805(value="100nF")
c_vdd3[1] += u1[48]
c_vdd3[2] += gnd

# Bulk decoupling on the main rail
c_bulk = C_0805(value="10uF")
c_bulk[1] += vdd3v3
c_bulk[2] += gnd

# ===================== Reset circuit =====================
r_nrst = R_0805(value="10k")          # NRST pull-up
r_nrst[1] += vdd3v3
r_nrst[2] += u1[7]

c_nrst = C_0805(value="100nF")        # Reset RC
c_nrst[1] += u1[7]
c_nrst[2] += gnd

# ===================== HSE crystal (8 MHz) =====================
# Crystal is placed between pins 5 and 6; load caps to GND below.
c_hse1 = C_0805(value="100nF")
c_hse1[1] += u1[5]
c_hse1[2] += gnd

c_hse2 = C_0805(value="100nF")
c_hse2[1] += u1[6]
c_hse2[2] += gnd

# ===================== SWD debug interface =====================
r_swd = R_0805(value="1k")            # SWDIO series
r_swd[1] += u1[34]
r_swd[2] += swd

r_swd_pu = R_0805(value="10k")        # SWDIO pull-up
r_swd_pu[1] += vdd3v3
r_swd_pu[2] += swd

r_swclk_r = R_0805(value="1k")        # SWCLK series
r_swclk_r[1] += u1[37]
r_swclk_r[2] += swclk

r_swclk_pu = R_0805(value="10k")      # SWCLK pull-up
r_swclk_pu[1] += vdd3v3
r_swclk_pu[2] += swclk

# ===================== UART (USART1) =====================
r_uart_tx = R_0805(value="1k")        # TX series
r_uart_tx[1] += u1[30]
r_uart_tx[2] += uart_tx

r_uart_rx_pu = R_0805(value="10k")    # RX pull-up
r_uart_rx_pu[1] += vdd3v3
r_uart_rx_pu[2] += u1[31]
uart_rx += u1[31]

# ===================== SPI (SPI1) =====================
r_spi_nss = R_0805(value="1k")
r_spi_nss[1] += u1[14]
r_spi_nss[2] += spi_nss

r_spi_sck = R_0805(value="1k")
r_spi_sck[1] += u1[15]
r_spi_sck[2] += spi_sck

r_spi_miso_pu = R_0805(value="10k")
r_spi_miso_pu[1] += vdd3v3
r_spi_miso_pu[2] += u1[16]
spi_miso += u1[16]

r_spi_mosi = R_0805(value="1k")
r_spi_mosi[1] += u1[17]
r_spi_mosi[2] += spi_mosi

# ===================== GPIO =====================
gpio1 += u1[2]                        # PC13

# ===================== Unused pins -> NC =====================
u1[3, 4, 10, 11, 12, 13, 18, 19, 21, 22,
    25, 26, 27, 28, 29, 32, 33, 38, 39, 40,
    41, 42, 43, 45, 46] += NC

ERC()
