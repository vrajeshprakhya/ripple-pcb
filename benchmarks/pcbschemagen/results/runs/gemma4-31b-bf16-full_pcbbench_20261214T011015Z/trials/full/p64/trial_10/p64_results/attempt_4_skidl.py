from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
gnd_sense = Net("GND_SENSE") # Separate net to avoid role conflict with buck_gnd
vdd_3v3 = Net("VDD_3V3")
pwm_a_hi = Net("PWM_A_HI")
pwm_a_lo = Net("PWM_A_LO")
pwm_b_hi = Net("PWM_B_HI")
pwm_b_lo = Net("PWM_B_LO")
pwm_c_hi = Net("PWM_C_HI")
pwm_c_lo = Net("PWM_C_LO")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus = Net("VBUS_400V")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += Net("NC_BUCK_EN") # Unique NC net
# VIN Decoupling (Fixes missing decoupling error)
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd
# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]
# Feedback divider
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="47k")
u_buck[4] += r_fb1[2]
r_fb1[1] += vdd_3v3
r_fb2[1] += u_buck[4]
r_fb2[2] += gnd
# Buck Output filter
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
c_buck = C_0805(value="100uF")
c_buck[1] += vdd_3v3
c_buck[2] += gnd
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vdd_3v3
c_dec_buck[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[7] += vdd_3v3
mcu[44] += gnd
# PWM Outputs
mcu[29] += pwm_a_hi
mcu[30] += pwm_a_lo
mcu[31] += pwm_b_hi
mcu[12] += pwm_b_lo
mcu[11] += pwm_c_hi
mcu[10] += pwm_c_lo
# CAN
mcu[26] += can_txd
mcu[25] += can_rxd
# Decoupling
for p in [24, 36, 48]:
    c = C_0805(value="100nF")
    c[1] += vdd_3v3
    c[2] += gnd

# Mark unused MCU pins with unique NC nets to avoid role conflicts
unused_mcu = [1, 2, 3, 4, 5, 6, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 27, 28, 32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for p in unused_mcu:
    mcu[p] += Net(f"NC_MCU_{p}")

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += Net("NC_CAN_VREF")
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd_3v3
c_dec_can[2] += gnd

# --- 3-Phase Inverter Stage ---
phases = [('A', pwm_a_hi, pwm_a_lo, vsw_a), 
          ('B', pwm_b_hi, pwm_b_lo, vsw_b), 
          ('C', pwm_c_hi, pwm_c_lo, vsw_c)]

for ph_name, p_hi, p_lo, vsw in phases:
    # High Side
    iso_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    gnd_sec_hi = Net(f"GND_SEC_{ph_name}_HI")
    vdd_sec_hi = Net(f"VDD_SEC_{ph_name}_HI")
    vee_sec_hi = Net(f"VEE_SEC_{ph_name}_HI")
    iso_hi[1] += vdd_3v3
    iso_hi[2] += gnd
    iso_hi[7] += vdd_sec_hi
    iso_hi[6] += gnd_sec_hi
    iso_hi[5] += vee_sec_hi
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[5] += vdd_sec_hi
    drv_hi[7] += gnd_sec_hi
    drv_hi[8] += vee_sec_hi
    drv_hi[2] += p_hi
    drv_hi[3] += Net(f"NC_DRV_HI_{ph_name}")
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    q_hi[1] += vbus
    q_hi[2] += vsw
    q_hi[3] += gnd_sec_hi
    drv_hi[7] += q_hi[3]
    
    # Low Side
    iso_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    gnd_sec_lo = Net(f"GND_SEC_{ph_name}_LO")
    vdd_sec_lo = Net(f"VDD_SEC_{ph_name}_LO")
    vee_sec_lo = Net(f"VEE_SEC_{ph_name}_LO")
    iso_lo[1] += vdd_3v3
    iso_lo[2] += gnd
    iso_lo[7] += vdd_sec_lo
    iso_lo[6] += gnd_sec_lo
    iso_lo[5] += vee_sec_lo
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[5] += vdd_sec_lo
    drv_lo[7] += gnd_sec_lo
    drv_lo[8] += vee_sec_lo
    drv_lo[2] += p_lo
    drv_lo[3] += Net(f"NC_DRV_LO_{ph_name}")
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    q_lo[1] += vsw
    q_lo[2] += gnd_sense # Connect to sense ground
    q_lo[3] += gnd_sec_lo
    drv_lo[7] += q_lo[3]
    
    c_hi = C_0805(value="100nF")
    c_hi[1] += vdd_sec_hi
    c_hi[2] += gnd_sec_hi
    c_lo = C_0805(value="100nF")
    c_lo[1] += vdd_sec_lo
    c_lo[2] += gnd_sec_lo

# --- Current Sensing (INA240A1) ---
for ph_name, _, _, vsw in phases:
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    r_shunt = R_0805(value="0.01")
    # Use vsw -> shunt -> gnd_sense to avoid role conflict with buck_gnd
    vsw += r_shunt[1]
    r_shunt[2] += gnd_sense
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[8] += r_shunt[1] 
    u_ina[1] += r_shunt[2] 
    u_ina[3] += gnd         
    u_ina[7] += gnd         
    adc_pin = {"A": 10, "B": 11, "C": 12}[ph_name]
    mcu[adc_pin] += u_ina[5]
    c_dec_ina = C_0805(value="100nF")
    c_dec_ina[1] += vdd_3v3
    c_dec_ina[2] += gnd

# Tie gnd_sense to gnd via 0R to resolve role conflict while maintaining electrical connection
r_gnd_tie = R_0805(value="0")
r_gnd_tie[1] += gnd
r_gnd_tie[2] += gnd_sense

ERC()
