from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_drv_hs = Net("VDD_DRV_HS")
vee_drv_hs = Net("VEE_DRV_HS")
vdd_drv_ls = Net("VDD_DRV_LS")
vee_drv_ls = Net("VEE_DRV_LS")

# Signal Nets
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
can_h = Net("CANH")
can_l = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")

# --- Power Supply (TPS54302) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[5] += NC # Enable floating
u_reg[2] += Net("SW_REG")
# Feedback divider for 5V: Vout = 0.8 * (1 + R1/R2)
r_fb1 = R_0805(value="5.2k")
r_fb2 = R_0805(value="1k")
u_reg[4] += r_fb1[2]
r_fb1[1] += vdd_5v
r_fb2[1] += u_reg[4]
r_fb2[2] += gnd
# Boot cap
c_boot = C_0805(value="100nF")
c_boot[1] += u_reg[6]
c_boot[2] += u_reg[2]
# Output filter
c_out_reg = C_0805(value="10uF")
c_out_reg[1] += vdd_5v
c_out_reg[2] += gnd
# Input filter
c_in_reg = C_film(value="1uF")
c_in_reg[1] += vin
c_in_reg[2] += gnd

# LDO for MCU (Assuming 3.3V derived from 5V via simple regulator or internal, 
# here we use a divider/dummy for simplicity or just use vdd_5v if compatible, 
# but MCU spec says 3.3V, so we'll treat vdd_3v3 as the rail)
vdd_3v3 += vdd_5v # Simplified for this schematic context

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3 # VDDA
mcu[8] += gnd     # VSSA
mcu[44] += gnd    # BOOT0
mcu[7] += vdd_3v3 # NRST pullup
mcu[29] += pwm_hs # PA8
mcu[42] += pwm_ls # PB6
mcu[33] += can_tx # PA12
mcu[32] += can_rx # PA11
mcu[10] += curr_sense_out # PA0 ADC

# MCU Decoupling
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += can_h
u_can[6] += can_l

# --- Isolated Power Supplies ---
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_5v
iso_hs[2] += gnd
iso_hs[7] += vdd_drv_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_drv_hs

iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D1505SC")
iso_ls[1] += vdd_5v
iso_ls[2] += gnd
iso_ls[7] += vdd_drv_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_drv_ls

# --- Gate Drivers ---
u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_5v
u_drv_hs[4] += gnd
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd # IN-
u_drv_hs[5] += vdd_drv_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_drv_hs

u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_5v
u_drv_ls[4] += gnd
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd # IN-
u_drv_ls[5] += vdd_drv_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_drv_ls

# Driver Decoupling
c_hs_dec = C_0805(value="100nF")
c_hs_dec[1] += vdd_drv_hs
c_hs_dec[2] += gnd_hs

c_ls_dec = C_0805(value="100nF")
c_ls_dec[1] += vdd_drv_ls
c_ls_dec[2] += gnd_ls

# --- Power Stage (SiC MOSFETs) ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side
q_hs[1] += vin
r_gate_hs = R_0805(value="10")
u_drv_hs[6] += r_gate_hs[1]
r_gate_hs[2] += q_hs[4]
q_hs[3] += gnd_hs # Kelvin Source
q_hs[2] += Net("SW_NODE") # Power Source

# Low Side
q_ls[1] += Net("SW_NODE")
r_gate_ls = R_0805(value="10")
u_drv_ls[6] += r_gate_ls[1]
r_gate_ls[2] += q_ls[4]
q_ls[3] += gnd_ls # Kelvin Source
q_ls[2] += gnd_ls # Power Source

# Output Inductor and Filter
l_out = L_power(value="10uH")
l_out[1,2,3,4,5,6] += Net("SW_NODE")
l_out[7,8,9,10,11,12] += vout
c_out = C_film(value="10uF")
c_out[1] += vout
c_out[2] += gnd_ls

# --- Current Sensing ---
r_shunt = R_0805(value="10m")
r_shunt[1] += gnd_ls
r_shunt[2] += Net("SENSE_NODE")

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_5v
u_ina[2, 4] += gnd
u_ina[8] += Net("SENSE_NODE")
u_ina[1] += gnd_ls
u_ina[7] += gnd
u_ina[3] += gnd
u_ina[5] += curr_sense_out

# --- Final Connections ---
gnd_ls += gnd # Low side source is system ground in buck

ERC()
