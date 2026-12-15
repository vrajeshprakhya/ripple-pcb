from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

gnd_pri = Net("GND_PRI")
gnd_sec_ls = Net("GND_SEC_LS")

vdd_pri = Net("VDD_PRI") 
vdd_drv = Net("VDD_DRV") 
vee_drv = Net("VEE_DRV") 

sw_node = Net("SW")
reg_sw = Net("REG_SW") # Separate net for TPS54302 SW pin
reg_boot = Net("REG_BOOT") # Separate net for TPS54302 BOOT pin

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Side Power (VIN -> VDD_PRI) ---
u_reg = Part("test", "TPS54302", footprint="test:TPS54302")
u_reg[3] += vin
u_reg[1] += gnd_pri
u_reg[2] += reg_sw    # SW pin to its own net
u_reg[6] += reg_boot  # BOOT pin to its own net
u_reg[5] += NC        # EN floating defaults to enabled

# Boot strap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += reg_boot
c_boot[2] += reg_sw

# Output filter for regulator (VDD_PRI)
l_reg = Part("test", "L", value="4.7uH", footprint="test:L_0805")
reg_sw += l_reg[1]
l_reg[2] += vdd_pri

# Feedback divider for ~5V
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_pri += r_fb1[1]
r_fb1[2] += u_reg[4]
u_reg[4] += r_fb2[1]
r_fb2[2] += gnd_pri

c_reg_in = C_0805(value="10uF")
c_reg_in[1] += vin
c_reg_in[2] += gnd_pri
c_reg_out = C_0805(value="100uF")
c_reg_out[1] += vdd_pri
c_reg_out[2] += gnd_pri

# --- Isolated Power Supply (VIN -> VDD_DRV) ---
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin       
iso_pwr[2] += gnd_pri   
iso_pwr[7] += vdd_drv   
iso_pwr[6] += gnd_sec_ls 
iso_pwr[5] += vee_drv   

c_iso_in = C_0805(value="10uF")
c_iso_in[1] += vin
c_iso_in[2] += gnd_pri
c_iso_out = C_0805(value="10uF")
c_iso_out[1] += vdd_drv
c_iso_out[2] += gnd_sec_ls

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri    # VCC
u_drv[9] += gnd_pri     # GND
u_drv[3] += gnd_pri     # COM
u_drv[10] += pwm_h      # IN+
u_drv[11] += pwm_l      # IN-
u_drv[14] += vdd_pri    # RST/EN
u_drv[5] += vdd_drv     # VDD
u_drv[8] += vee_drv     # VEE
u_drv[1] += NC          # AIN
u_drv[2] += NC          # OC
u_drv[7] += NC          # CLMPI
u_drv[12] += NC         # RDY
u_drv[13] += NC         # FLT
u_drv[16] += NC         # APWM

c_drv_vcc = C_0805(value="100nF")
c_drv_vcc[1] += vdd_pri
c_drv_vcc[2] += gnd_pri
c_drv_vdd = C_0805(value="100nF")
c_drv_vdd[1] += vdd_drv
c_drv_vdd[2] += gnd_sec_ls

# --- Power Stage ---
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hs[2] += vin          # Drain
q_hs[3] += sw_node      # Source
q_ls[2] += sw_node      # Drain
q_ls[3] += gnd_sec_ls   # Source

# --- Gate Drive Networks ---
# High Side Gate
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="4.7")
d_on_hs = D_SOD123()
d_off_hs = D_SOD123()

u_drv[4] += d_on_hs[1]   # OUTH -> Diode -> R_on -> Gate
d_on_hs[2] += r_on_hs[1]
r_on_hs[2] += q_hs[1]

u_drv[4] += r_off_hs[1]  # OUTH -> R_off -> Diode -> Gate
r_off_hs[2] += d_off_hs[1]
d_off_hs[2] += q_hs[1]

# Low Side Gate
r_on_ls = R_0805(value="10")
r_off_ls = R_0805(value="4.7")
d_on_ls = D_SOD123()
d_off_ls = D_SOD123()

u_drv[6] += d_on_ls[1]   # OUTL -> Diode -> R_on -> Gate
d_on_ls[2] += r_on_ls[1]
r_on_ls[2] += q_ls[1]

u_drv[6] += r_off_ls[1]  # OUTL -> R_off -> Diode -> Gate
r_off_ls[2] += d_off_ls[1]
d_off_ls[2] += q_ls[1]

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

c_out = C_film(value="10uF")
c_out[1] += vout
c_out[2] += gnd_sec_ls

ERC()
