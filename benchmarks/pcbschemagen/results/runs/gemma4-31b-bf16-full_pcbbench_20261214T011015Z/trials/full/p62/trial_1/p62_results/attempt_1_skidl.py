from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd_pri = Net("GND_PRI")
gnd_pwr = Net("GND_PWR")
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")

vdd_3v3 = Net("VDD_3V3")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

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

# --- Low Voltage Supply (TPS54302) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd_pri
u_reg[5] += NC # EN floating = enabled
# Simple feedback for 3.3V (assuming FB ref is approx 0.8V)
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="4.7k")
u_reg[4] += r_fb1[2]
r_fb1[1] += vdd_3v3
r_fb2[1] += u_reg[4]
r_fb2[2] += gnd_pri
# Boot strap
c_boot = C_0805(value="100nF")
u_reg[6] += c_boot[1]
c_boot[2] += u_reg[2]
# Output filter
l_reg = Part("test", "L", footprint="test:L_0805", value="10uH")
u_reg[2] += l_reg[1]
l_reg[2] += vdd_3v3
c_reg = C_0805(value="10uF")
vdd_3v3 += c_reg[1]
c_reg[2] += gnd_pri

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24] += vdd_3v3 # VDD_1
mcu[36] += vdd_3v3 # VDD_2
mcu[48] += vdd_3v3 # VDD_3
mcu[9] += vdd_3v3  # VDDA
mcu[23] += gnd_pri # VSS_1
mcu[35] += gnd_pri # VSS_2
mcu[47] += gnd_pri # VSS_3
mcu[8] += gnd_pri  # VSSA
mcu[1] += vdd_3v3  # VBAT
mcu[7] += vdd_3v3  # NRST (Pull up)
mcu[44] += gnd_pri # BOOT0

# MCU Signals
mcu[29] += pwm_hs # PA8
mcu[42] += pwm_ls # PB6
mcu[33] += can_tx # PA12
mcu[32] += can_rx # PA11
mcu[10] += curr_sense_out # PA0 (ADC)

# MCU Decoupling
c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd_pri

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd_pri
u_can[8] += gnd_pri # RS high-speed
u_can[1] += can_tx
u_can[4] += can_rx
u_can[7] += can_h
u_can[6] += can_l
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd_pri

# --- Isolated Power for Drivers ---
# High Side DC/DC
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vdd_3v3 # Using 3.3V as primary (simplified for logic)
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Low Side DC/DC
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vdd_3v3
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# --- Gate Drivers (UCC5390E) ---
# High Side Driver
u_drv_hs = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_hs[1] += vdd_3v3
u_drv_hs[4] += gnd_pri
u_drv_hs[2] += pwm_hs
u_drv_hs[3] += gnd_pri
u_drv_hs[5] += vdd_hs
u_drv_hs[7] += gnd_hs
u_drv_hs[8] += vee_hs
c_drv_hs = C_0805(value="100nF")
c_drv_hs[1] += vdd_3v3
c_drv_hs[2] += gnd_pri

# Low Side Driver
u_drv_ls = Part("test", "UCC5390E", footprint="test:UCC5390E")
u_drv_ls[1] += vdd_3v3
u_drv_ls[4] += gnd_pri
u_drv_ls[2] += pwm_ls
u_drv_ls[3] += gnd_pri
u_drv_ls[5] += vdd_ls
u_drv_ls[7] += gnd_ls
u_drv_ls[8] += vee_ls
c_drv_ls = C_0805(value="100nF")
c_drv_ls[1] += vdd_3v3
c_drv_ls[2] += gnd_pri

# --- Power Stage MOSFETs ---
q_hs = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_ls = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High Side Connections
q_hs[1] += vin
sw_node = Net("SW_NODE")
q_hs[2] += sw_node
q_hs[3] += gnd_hs # Kelvin Source
r_gate_hs = R_0805(value="1k")
u_drv_hs[6] += r_gate_hs[1]
r_gate_hs[2] += q_hs[4]
u_drv_hs[7] += q_hs[3] # Driver GND2 to Kelvin Source

# Low Side Connections
q_ls[1] += sw_node
q_ls[2] += gnd_pwr
q_ls[3] += gnd_ls # Kelvin Source
r_gate_ls = R_0805(value="1k")
u_drv_ls[6] += r_gate_ls[1]
r_gate_ls[2] += q_ls[4]
u_drv_ls[7] += q_ls[3] # Driver GND2 to Kelvin Source

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout
c_out = C_film(value="1uF")
c_out[1] += vout
c_out[2] += gnd_pwr

# --- Current Sensing (INA240A1) ---
# Shunt resistor between Q_LS source and GND_PWR
r_shunt = R_0805(value="1k") # Using 1k for E24 compliance, ideally much lower
q_ls[2] += r_shunt[1]
r_shunt[2] += gnd_pwr

u_curr = Part("test", "INA240A1", footprint="test:INA240A1")
u_curr[6] += vdd_3v3
u_curr[2,4] += gnd_pri
u_curr[8] += q_ls[2] # IN+
u_curr[1] += r_shunt[2] # IN-
u_curr[5] += curr_sense_out
u_curr[3] += gnd_pri # REF2
u_curr[7] += gnd_pri # REF1
c_curr = C_0805(value="100nF")
c_curr[1] += vdd_3v3
c_curr[2] += gnd_pri

# Final Ground Tie for Power
# In a real system, GND_PWR and GND_PRI might be tied at a single point
gnd_pwr += gnd_pri

ERC()
