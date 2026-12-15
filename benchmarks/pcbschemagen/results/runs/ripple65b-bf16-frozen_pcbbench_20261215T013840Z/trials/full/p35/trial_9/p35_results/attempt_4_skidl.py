from skidl import *

# ==================== Nets ====================
vdd3v3  = Net("VDD3V3")     # 3.3 V input supply
gnd     = Net("GND")        # ground

# Output interface nets
spi     = Net("SPI")        # SPI bus output
uart    = Net("UART")       # UART TX output
gpio    = Net("GPIO")       # general-purpose GPIO output

# Internal signal nets
nrst    = Net("NRST")
osc_in  = Net("OSC_IN")
osc_out = Net("OSC_OUT")
swdio   = Net("SWDIO")
swclk   = Net("SWCLK")

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== MCU ====================
u1 = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# ---- Power pins ----
u1[1]  += vdd3v3    # VBAT
u1[8]  += gnd       # VSSA
u1[9]  += vdd3v3    # VDDA
u1[23] += gnd       # VSS_1
u1[24] += vdd3v3    # VDD_1
u1[35] += gnd       # VSS_2
u1[36] += vdd3v3    # VDD_2
u1[47] += gnd       # VSS_3
u1[48] += vdd3v3    # VDD_3

# ---- 100 nF decoupling on every VDD pin ----
c_vbat = C_0805(value="100nF"); c_vbat[1] += u1[1];  c_vbat[2] += gnd
c_vdda = C_0805(value="100nF"); c_vdda[1] += u1[9];  c_vdda[2] += gnd
c_vdd1 = C_0805(value="100nF"); c_vdd1[1] += u1[24]; c_vdd1[2] += gnd
c_vdd2 = C_0805(value="100nF"); c_vdd2[1] += u1[36]; c_vdd2[2] += gnd
c_vdd3 = C_0805(value="100nF"); c_vdd3[1] += u1[48]; c_vdd3[2] += gnd

# ---- 10 uF bulk cap on the 3.3 V rail ----
c_bulk = C_0805(value="10uF"); c_bulk[1] += vdd3v3; c_bulk[2] += gnd

# ---- Reset circuit: 10 k pull-up + 100 nF ----
r_nrst = R_0805(value="10k"); r_nrst[1] += u1[7]; r_nrst[2] += vdd3v3
c_nrst = C_0805(value="100nF"); c_nrst[1] += u1[7]; c_nrst[2] += gnd

# ---- BOOT0 pull-down (tie low for flash boot) ----
r_boot0 = R_0805(value="10k"); r_boot0[1] += u1[44]; r_boot0[2] += gnd

# ---- 8 MHz crystal between PD0 (OSC_IN) and PD1 (OSC_OUT) ----
c_osc1 = C_0805(value="100nF"); c_osc1[1] += u1[5]; c_osc1[2] += gnd
c_osc2 = C_0805(value="100nF"); c_osc2[1] += u1[6]; c_osc2[2] += gnd

# ---- SWD debug interface ----
u1[34] += swdio     # PA13 / SWDIO
u1[37] += swclk     # PA14 / SWCLK

# ---- UART: PA9 = TX, PA10 = RX (with 10 k pull-up) ----
u1[30] += uart      # PA9 / USART1_TX
r_uart_rx = R_0805(value="10k"); r_uart_rx[1] += u1[31]; r_uart_rx[2] += vdd3v3

# ---- SPI: PA5 = SCK ----
u1[15] += spi       # PA5 / SPI1_SCK

# ---- GPIO: PA0 ----
u1[10] += gpio      # PA0

# ==================== NC pins ====================
for pin in [2, 3, 4, 11, 12, 13, 14, 16, 17, 18, 19, 20,
            21, 22, 25, 26, 27, 28, 29, 32, 33, 38, 39, 40,
            41, 42, 43, 45, 46]:
    u1[pin] += NC

ERC()
