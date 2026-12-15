from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# Isolation Domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

# Control Nets
pwm_hs = Net("PWM_HS")
pwm_ls = Net("PWM_LS")
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h_ext = Net("CANH")
can_l_ext = Net("CANL")
curr_sense_out = Net("CURR_SENSE_OUT")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (3.3V) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd
u_reg[2] += Net("SW_REG")
u_reg[5] += NC # EN floating = enabled
u_reg[6] += Net("BOOT_REG")
# Feedback divider for 3.3V (Simplified)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_reg[4] += r_fb1[2]
r_fb1[1] += vdd_3v3
r_fb2[1] += u_reg[4]
r_fb2[2] += gnd
# Note: In real circuit, SW_REG and BOOT_REG need caps/inductor
# For schematic logic, we treat vdd_3v3 as the output rail.
# We'll assume the regulator output is connected to vdd_3v3.
# (TPS54302 is a buck, usually requires an external inductor on SW)
# For the sake of this model, we map the logic:
vdd_3v3 += u_reg[2] 

c_reg_dec = C_0805(value="100nF")
c_reg_dec[1] += vdd_3v3
c_reg_dec[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24] += vdd_3v3 # VDD_1
mcu[36] += vdd_3v3 # VDD_2
mcu[48] += vdd_3v3 # VDD_3
mcu[9] += vdd_3v3  # VDDA
mcu[23] += gnd     # VSS_1
mcu[35] += gnd     # VSS_2
mcu[47] += gnd     # VSS_3
mcu[8] += gnd      # VSSA
mcu[7] += vdd_3v3  # NRST pull-up
mcu[44] += gnd     # BOOT0 low

# PWM Outputs
mcu[29] += pwm_hs  # PA8
mcu[42] += pwm_ls  # PB6

# CAN Interface
mcu[33] += can_txd_ext # PA12 (TX)
mcu[32] += can_rxd_ext # PA11 (RX)

# ADC Input for Current Sense
mcu[10] += curr_sense_out # PA0

# MCU Decoupling
for pin in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += mcu[pin]
    c_dec[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[1] += mcu[33] # TXD
u_can[4] += mcu[32] # RXD
u_can[7] += can_h_ext
u_can[6] += can_l_ext
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

# --- High Side Driver & Power ---
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_3v3
iso_hs[2] += gnd
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_3v3
u_drv_hs[4] += gnd
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd # IN-
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_hs

q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
r_gate_hs = R_0805(value="10")
u_drv_hs[6] += r_gate_hs[1]
r_gate_hs[2] += q_hs[4] # Gate
q_hs[1] += vin # Drain
q_hs[2] += Net("SW_NODE") # Source
q_hs[3] += gnd_hs # Kelvin Source
u_drv_hs[7] += q_hs[3] # Driver GND2 -> KS

c_drv_hs_dec = C_0805(value="100nF")
c_drv_hs_dec[1] += vdd_hs
c_drv_hs_dec[2] += gnd_hs

# --- Low Side Driver & Power ---
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_3v3
iso_ls[2] += gnd
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_3v3
u_drv_ls[4] += gnd
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_ls

q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
r_gate_ls = R_0805(value="10")
u_drv_ls[6] += r_gate_ls[1]
r_gate_ls[2] += q_ls[4] # Gate
q_ls[1] += Net("SW_NODE") # Drain
q_ls[2] += gnd_ls # Source
q_ls[3] += gnd_ls # Kelvin Source
u_drv_ls[7] += q_ls[3] # Driver GND2 -> KS

c_drv_ls_dec = C_0805(value="100nF")
c_drv_ls_dec[1] += vdd_ls
c_drv_ls_dec[2] += gnd_ls

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += Net("SW_NODE")
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_ls

# --- Current Sensing ---
r_shunt = R_0805(value="10") # Shunt resistor
r_shunt[1] += vout
r_shunt[2] += Net("VOUT_SENSE")

u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
u_ina[6] += vdd_3v3
u_ina[2] += gnd
u_ina[4] += gnd
u_ina[8] += vout # IN+
u_ina[1] += Net("VOUT_SENSE") # IN-
u_ina[5] += curr_sense_out
u_ina[3] += gnd # REF2
u_ina[7] += gnd # REF1
c_ina_dec = C_0805(value="100nF")
c_ina_dec[1] += vdd_3v3
c_ina_dec[2] += gnd

ERC()
