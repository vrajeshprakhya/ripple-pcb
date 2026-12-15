from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vcc_pri = Net("VCC_PRI")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# Outputs
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
vsw_3 = Net("VSW_3")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += Net("NC_BUCK_EN") # Unique net to avoid role conflict

# Buck Switch and Bootstrap
sw_node = Net("BUCK_SW")
u_buck[2] += sw_node
l_buck = L_0805(value="10uH")
sw_node += l_buck[1]
l_buck[2] += vcc_pri

c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT pin
c_boot[2] += sw_node

# Feedback Divider
r_fb_top = R_0805(value="100k")
r_fb_bot = R_0805(value="10k")
vcc_pri += r_fb_top[1]
r_fb_top[2] += u_buck[4] # FB pin
u_buck[4] += r_fb_bot[1]
r_fb_bot[2] += gnd_pri

# Input/Output Caps
c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin
c_in_buck[2] += gnd_pri
c_out_buck = C_0805(value="10uF")
c_out_buck[1] += vcc_pri
c_out_buck[2] += gnd_pri

# --- Half-Bridge Generator ---
def create_half_bridge(phase_num, pwm_h, pwm_l, vsw_net):
    # Isolated Grounds and Rails
    gnd_sec = Net(f"GND_SEC_{phase_num}")
    vdd_sec = Net(f"VDD_SEC_{phase_num}")
    vee_sec = Net(f"VEE_SEC_{phase_num}")

    # Isolated DC/DC
    iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_pwr[1] += vcc_pri
    iso_pwr[2] += gnd_pri
    iso_pwr[7] += vdd_sec
    iso_pwr[6] += gnd_sec
    iso_pwr[5] += vee_sec

    # Gate Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[3] += gnd_pri
    drv[14] += vcc_pri # Enable
    drv[10] += pwm_h
    drv[11] += pwm_l
    drv[5] += vdd_sec
    drv[8] += vee_sec
    
    # Use unique nets for NC pins to avoid role conflicts
    drv[1] += Net(f"NC_DRV{phase_num}_1")
    drv[2] += Net(f"NC_DRV{phase_num}_2")
    drv[7] += Net(f"NC_DRV{phase_num}_7")
    drv[12] += Net(f"NC_DRV{phase_num}_12")
    drv[13] += Net(f"NC_DRV{phase_num}_13")
    drv[16] += Net(f"NC_DRV{phase_num}_16")

    # Decoupling for Driver
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec

    # MOSFETs
    q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

    q_high[2] += vin # Drain to VIN
    q_high[3] += vsw_net # Source to Output
    q_low[2] += vsw_net # Drain to Output
    q_low[3] += gnd_sec # Source to isolated GND

    # Gate Drive Networks (Independent On/Off)
    def create_gate_network(drv_pin, mos_gate_pin):
        r_on = R_0805(value="10")
        r_off = R_0805(value="4.7")
        d_off = D_BAT165()
        
        # Path 1: Driver -> R_on -> Gate (Turn-on)
        drv_pin += r_on[1]
        r_on[2] += mos_gate_pin
        
        # Path 2: Gate -> D_off -> R_off -> Driver (Turn-off)
        mos_gate_pin += d_off[1] # Anode
        d_off[2] += r_off[1]      # Cathode
        r_off[2] += drv_pin

    create_gate_network(drv[4], q_high[1])
    create_gate_network(drv[6], q_low[1])

# Instantiate 3 phases
create_half_bridge(1, pwm_1h, pwm_1l, vsw_1)
create_half_bridge(2, pwm_2h, pwm_2l, vsw_2)
create_half_bridge(3, pwm_3h, pwm_3l, vsw_3)

ERC()
