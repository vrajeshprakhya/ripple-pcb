from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_5v = Net("VDD_5V")
vdd_3v3 = Net("VDD_3V3")

# PWM signals from MCU
pwm_ah = Net("PWM_AH")
pwm_al = Net("PWM_AL")
pwm_bh = Net("PWM_BH")
pwm_bl = Net("PWM_BL")
pwm_ch = Net("PWM_CH")
pwm_cl = Net("PWM_CL")

# Phase Outputs
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC 
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
u_buck[4] += r_fb1[2]
r_fb1[1] += vdd_5v
r_fb2[1] += r_fb1[2]
r_fb2[2] += gnd_pri
u_buck[2] += vdd_5v 
u_buck[6] += NC 

# MCU Power
vdd_3v3 += vdd_5v 

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power and System Pins
mcu[1] += vdd_3v3 # VBAT
mcu[7] += vdd_3v3 # NRST
mcu[8] += gnd_pri # VSSA
mcu[9] += vdd_3v3 # VDDA
mcu[23, 35, 47] += gnd_pri # VSS
mcu[24, 36, 48] += vdd_3v3 # VDD
mcu[44] += gnd_pri # BOOT0

# PWM Mapping
mcu[29] += pwm_ah # PA8
mcu[30] += pwm_al # PA9
mcu[31] += pwm_bh # PA10
mcu[32] += pwm_bl # PA11
mcu[33] += pwm_ch # PA12
mcu[34] += pwm_cl # PA13

# Current Sense Inputs (ADC)
mcu[10] += Net("SENSE_A") # PA0
mcu[11] += Net("SENSE_B") # PA1

# Mark all other pins as NC to satisfy ERC
unused_mcu_pins = [
    2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 19, 20, 
    21, 22, 25, 26, 27, 28, 37, 38, 39, 40, 41, 42, 43, 45, 46
]
for pin in unused_mcu_pins:
    mcu[pin] += NC

# --- Half-Bridge Helper Function ---
def create_half_bridge(phase_name, pwm_h, pwm_l, vsw_net):
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vdd_5v
    dcdc[2] += gnd_pri
    
    vdd_sec = Net(f"VDD_{phase_name}")
    gnd_sec = Net(f"GND_{phase_name}")
    vee_sec = Net(f"VEE_{phase_name}")
    
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    drv_h = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_l = Part("test", "UCC5390E", footprint="test:UCC5390E")
    
    for drv in [drv_h, drv_l]:
        drv[1] += vdd_5v
        drv[4] += gnd_pri
        drv[5] += vdd_sec
        drv[7] += gnd_sec
        drv[8] += vee_sec
        c_dec = C_0805(value="100nF")
        c_dec[1] += vdd_5v
        c_dec[2] += gnd_pri
        
    drv_h[2] += pwm_h
    drv_h[3] += gnd_pri
    drv_l[2] += pwm_l
    drv_l[3] += gnd_pri
    
    q_h = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_l = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    
    q_h[1] += vin
    q_h[2] += vsw_net
    q_l[1] += vsw_net
    q_l[2] += gnd_pri
    
    rg_h = R_0805(value="10")
    rg_l = R_0805(value="10")
    
    drv_h[6] += rg_h[1]
    rg_h[2] += q_h[4]
    drv_h[7] += q_h[3] 
    
    drv_l[6] += rg_l[1]
    rg_l[2] += q_l[4]
    drv_l[7] += q_l[3]

create_half_bridge("A", pwm_ah, pwm_al, vsw_a)
create_half_bridge("B", pwm_bh, pwm_bl, vsw_b)
create_half_bridge("C", pwm_ch, pwm_cl, vsw_c)

# --- Current Sensing ---
for phase, net_name in [("A", "SENSE_A"), ("B", "SENSE_B")]:
    ina = Part("test", "INA240A1", footprint="test:INA240A1")
    ina[6] += vdd_5v
    ina[2, 4] += gnd_pri
    ina[7, 3] += gnd_pri 
    ina[5] += Net(net_name)
    ina[1, 8] += NC 

c_mcu = C_0805(value="100nF")
c_mcu[1] += vdd_3v3
c_mcu[2] += gnd_pri

ERC()
