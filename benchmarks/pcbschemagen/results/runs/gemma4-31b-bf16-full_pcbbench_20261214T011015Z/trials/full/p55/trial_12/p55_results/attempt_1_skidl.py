from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
vdd_3v3 = Net("VDD_3V3")

# CAN Nets
can_txd_ext = Net("CAN_TXD")
can_rxd_ext = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")

# PWM Nets from MCU
pwm_p1 = Net("PWM_P1")
pwm_p2 = Net("PWM_P2")
pwm_s1 = Net("PWM_S1")
pwm_s2 = Net("PWM_S2")

# Isolation Domains
gnd_p_ls = Net("GND_P_LS")
gnd_p_hs = Net("GND_P_HS")
gnd_s_ls = Net("GND_S_LS")
gnd_s_hs = Net("GND_S_HS")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# --- Power Supply (Buck for MCU) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += NC
# Feedback divider for 3.3V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
u_buck[4] += r_fb1[2]
r_fb1[1] += vdd_3v3
r_fb2[1] += u_buck[4]
r_fb2[2] += gnd
u_buck[2] += C_0805(value="10uF")[1] # Simplified inductor/cap
C_0805(value="10uF")[1] += gnd # This is a placeholder for the buck LC filter

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47, 8] += gnd
mcu[44] += gnd # BOOT0
mcu[7] += vdd_3v3 # NRST pullup
mcu[29] += pwm_p1 # PA8
mcu[30] += pwm_p2 # PA9
mcu[31] += pwm_s1 # PA10
mcu[32] += pwm_s2 # PA11
mcu[26] += can_txd_ext # PB13
mcu[25] += can_rxd_ext # PB12

# MCU Decoupling
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# --- CAN Transceiver ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_3v3
can_trv[2] += gnd
can_trv[8] += gnd # High speed
can_trv[1] += mcu[26]
can_trv[4] += mcu[25]
can_trv[7] += can_h
can_trv[6] += can_l

# --- Current Sense ---
ina = Part("test", "INA240A1", footprint="test:INA240A1")
ina[6] += vdd_3v3
ina[2, 4] += gnd
ina[7, 3] += gnd
# Shunt connection (simplified)
r_shunt = R_0805(value="10m")
vin += r_shunt[1]
r_shunt[2] += ina[8]
ina[1] += Net("SENSE_LOW")

# --- DAB Power Stage ---
# Primary Bridge
q_p1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_p4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Secondary Bridge
q_s1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s3 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_s4 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Bridge Connections
# Primary
vin += q_p1[2]
vin += q_p3[2]
q_p1[3] += q_p2[2]
q_p3[3] += q_p4[2]
q_p2[3] += gnd_p_ls
q_p4[3] += gnd_p_ls

# Secondary
vout += q_s1[2]
vout += q_s3[2]
q_s1[3] += q_s2[2]
q_s3[3] += q_s4[2]
q_s2[3] += gnd_s_ls
q_s4[3] += gnd_s_ls

# Transformer and Inductor
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += q_p1[3] # Pri 1
xfmr[4,5,6] += q_p3[3] # Pri 2
xfmr[7,8,9] += q_s1[3] # Sec 1
xfmr[10,11,12] += q_s3[3] # Sec 2

l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_res[1,2,3,4,5,6] += xfmr[1,2,3]
l_res[7,8,9,10,11,12] += q_p1[3] # Simplified placement

# --- Gate Drivers and Isolated Power ---
def add_half_bridge_driver(pwm_net, q_high, q_low, gnd_ref, domain_name):
    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    # Isolated Power
    iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    # Driver Logic
    drv[15] += vdd_3v3
    drv[9] += gnd
    drv[10] += pwm_net
    drv[11] += NC
    drv[14] += vdd_3v3
    
    # Isolated Power Connections
    iso[1] += vdd_3v3 # Simplified: using 3.3V as primary input for the DC/DC
    iso[2] += gnd
    iso[7] += drv[5]   # VDD
    iso[6] += drv[3]   # COM
    iso[5] += drv[8]   # VEE
    
    # Driver to MOSFETs
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    
    drv[4] += rg_h[1]
    rg_h[2] += q_high[1]
    
    drv[6] += rg_l[1]
    rg_l[2] += q_low[1]
    
    # Return paths
    q_high[3] += drv[3] # High side source to driver COM
    q_low[3] += drv[3]  # Low side source to driver COM
    
    # Decoupling
    c_iso = C_0805(value="100nF")
    c_iso[1] += drv[5]
    c_iso[2] += drv[3]
    
    return drv

# Instantiate drivers for the 4 half-bridges
add_half_bridge_driver(pwm_p1, q_p1, q_p2, gnd_p_ls, "P1")
add_half_bridge_driver(pwm_p2, q_p3, q_p4, gnd_p_ls, "P2")
add_half_bridge_driver(pwm_s1, q_s1, q_s2, gnd_s_ls, "S1")
add_half_bridge_driver(pwm_s2, q_s3, q_s4, gnd_s_ls, "S2")

ERC()
