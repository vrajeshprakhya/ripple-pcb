from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")
vbus_400 = Net("VBUS_400")

# PWM Nets
pwm_a_hi, pwm_a_lo = Net("PWM_A_HI"), Net("PWM_A_LO")
pwm_b_hi, pwm_b_lo = Net("PWM_B_HI"), Net("PWM_B_LO")
pwm_c_hi, pwm_c_lo = Net("PWM_C_HI"), Net("PWM_C_LO")

# CAN Nets
can_txd, can_rxd = Net("CAN_TXD"), Net("CAN_RXD")
can_h, can_l = Net("CANH"), Net("CANL")

# Phase Output Nets
vsw_a, vsw_b, vsw_c = Net("VSW_A"), Net("VSW_B"), Net("VSW_C")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC 

# VIN Decoupling
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

# Buck Output & Feedback
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_3v3

# Feedback Divider to avoid role conflict (VDD_3V3 vs FB)
fb_net = Net("BUCK_FB")
u_buck[4] += fb_net
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += fb_net
fb_net += r_fb2[1]
r_fb2[2] += gnd

# Boot strap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

c_buck_out = C_0805(value="100uF")
c_buck_out[1] += vdd_3v3
c_buck_out[2] += gnd

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 

mcu[29] += pwm_a_hi 
mcu[30] += pwm_a_lo 
mcu[31] += pwm_b_hi 
mcu[32] += pwm_b_lo 
mcu[15] += pwm_c_hi 
mcu[16] += pwm_c_lo 
mcu[26] += can_txd 
mcu[25] += can_rxd 

# ADC Inputs
cur_a_net, cur_b_net, cur_c_net = Net("CUR_A"), Net("CUR_B"), Net("CUR_C")
mcu[10] += cur_a_net 
mcu[11] += cur_b_net 
mcu[12] += cur_c_net 

# All others NC
unused_mcu = [1, 2, 3, 4, 5, 6, 13, 14, 17, 18, 19, 20, 21, 22, 27, 28, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

# MCU Decoupling
for p in [24, 36, 48]:
    c = C_0805(value="100nF")
    c[1] += vdd_3v3
    c[2] += gnd

# --- CAN Transceiver ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd 
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC 
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd_3v3
c_dec_can[2] += gnd

# --- Inverter Phase Logic ---
phases = [('A', vsw_a, pwm_a_hi, pwm_a_lo, cur_a_net), 
          ('B', vsw_b, pwm_b_hi, pwm_b_lo, cur_b_net), 
          ('C', vsw_c, pwm_c_hi, pwm_c_lo, cur_c_net)]

for ph_name, ph_net, p_hi, p_lo, cur_net in phases:
    # --- High Side ---
    iso_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_hi[1] += vdd_3v3
    iso_hi[2] += gnd
    gnd_hi = Net(f"GND_{ph_name}_HI")
    vdd_hi = Net(f"VDD_{ph_name}_HI")
    vee_hi = Net(f"VEE_{ph_name}_HI")
    iso_hi[7] += vdd_hi
    iso_hi[6] += gnd_hi
    iso_hi[5] += vee_hi
    
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[2] += p_hi
    drv_hi[3] += gnd 
    drv_hi[5] += vdd_hi
    drv_hi[7] += gnd_hi
    drv_hi[8] += vee_hi
    
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_hi[1] += vbus_400
    q_hi[2] += ph_net
    q_hi[3] += gnd_hi # Kelvin Source
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    
    # --- Low Side ---
    iso_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_lo[1] += vdd_3v3
    iso_lo[2] += gnd
    gnd_lo = Net(f"GND_{ph_name}_LO") # Separate isolated ground
    vdd_lo = Net(f"VDD_{ph_name}_LO")
    vee_lo = Net(f"VEE_{ph_name}_LO")
    iso_lo[7] += vdd_lo
    iso_lo[6] += gnd_lo
    iso_lo[5] += vee_lo

    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[2] += p_lo
    drv_lo[3] += gnd 
    drv_lo[5] += vdd_lo
    drv_lo[7] += gnd_lo
    drv_lo[8] += vee_lo

    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo[1] += ph_net
    # Power Source is NOT the same as Kelvin Source
    q_lo_src = Net(f"SRC_{ph_name}")
    q_lo[2] += q_lo_src 
    q_lo[3] += gnd_lo # Kelvin Source
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    
    # --- Current Sensing ---
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[7, 3] += gnd 
    r_shunt = R_0805(value="0.01")
    # Shunt between MOSFET Source and GND
    q_lo_src += r_shunt[1]
    r_shunt[2] += gnd
    u_ina[8] += r_shunt[1] # Sense+
    u_ina[1] += r_shunt[2] # Sense-
    u_ina[5] += cur_net

    # Isolation Bridge: Low-side Kelvin source to Shunt (creates the GND_LO loop)
    # This connects the secondary side to the return path without merging GND nets
    gnd_lo += r_shunt[1] 

    # Decoupling
    c_hi = C_0805(value="100nF")
    c_hi[1] += vdd_hi
    c_hi[2] += gnd_hi
    c_lo = C_0805(value="100nF")
    c_lo[1] += vdd_lo
    c_lo[2] += gnd_lo

ERC()
