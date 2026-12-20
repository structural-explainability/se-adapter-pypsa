min

obj:

+20.0 Generator_p(0,coal)#0
+20.0 Generator_p(1,coal)#2
+20.0 Generator_p(2,coal)#4
+20.0 Generator_p(3,coal)#6
+35.0 Generator_p(0,gas)#1
+35.0 Generator_p(1,gas)#3
+35.0 Generator_p(2,gas)#5
+35.0 Generator_p(3,gas)#7


s.t.

Generator_fix_p_lower(0,coal)#0:
+1.0 Generator_p(0,coal)#0
>= -0.0
Generator_fix_p_lower(0,gas)#1:
+1.0 Generator_p(0,gas)#1
>= -0.0
Generator_fix_p_lower(1,coal)#2:
+1.0 Generator_p(1,coal)#2
>= -0.0
Generator_fix_p_lower(1,gas)#3:
+1.0 Generator_p(1,gas)#3
>= -0.0
Generator_fix_p_lower(2,coal)#4:
+1.0 Generator_p(2,coal)#4
>= -0.0
Generator_fix_p_lower(2,gas)#5:
+1.0 Generator_p(2,gas)#5
>= -0.0
Generator_fix_p_lower(3,coal)#6:
+1.0 Generator_p(3,coal)#6
>= -0.0
Generator_fix_p_lower(3,gas)#7:
+1.0 Generator_p(3,gas)#7
>= -0.0
Generator_fix_p_upper(0,coal)#8:
+1.0 Generator_p(0,coal)#0
<= 50.0
Generator_fix_p_upper(0,gas)#9:
+1.0 Generator_p(0,gas)#1
<= 40.0
Generator_fix_p_upper(1,coal)#10:
+1.0 Generator_p(1,coal)#2
<= 50.0
Generator_fix_p_upper(1,gas)#11:
+1.0 Generator_p(1,gas)#3
<= 40.0
Generator_fix_p_upper(2,coal)#12:
+1.0 Generator_p(2,coal)#4
<= 50.0
Generator_fix_p_upper(2,gas)#13:
+1.0 Generator_p(2,gas)#5
<= 40.0
Generator_fix_p_upper(3,coal)#14:
+1.0 Generator_p(3,coal)#6
<= 50.0
Generator_fix_p_upper(3,gas)#15:
+1.0 Generator_p(3,gas)#7
<= 40.0
StorageUnit_fix_p_dispatch_lower(0,battery)#16:
+1.0 StorageUnit_p_dispatch(0,battery)#8
>= -0.0
StorageUnit_fix_p_dispatch_lower(1,battery)#17:
+1.0 StorageUnit_p_dispatch(1,battery)#9
>= -0.0
StorageUnit_fix_p_dispatch_lower(2,battery)#18:
+1.0 StorageUnit_p_dispatch(2,battery)#10
>= -0.0
StorageUnit_fix_p_dispatch_lower(3,battery)#19:
+1.0 StorageUnit_p_dispatch(3,battery)#11
>= -0.0
StorageUnit_fix_p_dispatch_upper(0,battery)#20:
+1.0 StorageUnit_p_dispatch(0,battery)#8
<= -0.0
StorageUnit_fix_p_dispatch_upper(1,battery)#21:
+1.0 StorageUnit_p_dispatch(1,battery)#9
<= -0.0
StorageUnit_fix_p_dispatch_upper(2,battery)#22:
+1.0 StorageUnit_p_dispatch(2,battery)#10
<= -0.0
StorageUnit_fix_p_dispatch_upper(3,battery)#23:
+1.0 StorageUnit_p_dispatch(3,battery)#11
<= -0.0
StorageUnit_fix_p_store_lower(0,battery)#24:
+1.0 StorageUnit_p_store(0,battery)#12
>= -0.0
StorageUnit_fix_p_store_lower(1,battery)#25:
+1.0 StorageUnit_p_store(1,battery)#13
>= -0.0
StorageUnit_fix_p_store_lower(2,battery)#26:
+1.0 StorageUnit_p_store(2,battery)#14
>= -0.0
StorageUnit_fix_p_store_lower(3,battery)#27:
+1.0 StorageUnit_p_store(3,battery)#15
>= -0.0
StorageUnit_fix_p_store_upper(0,battery)#28:
+1.0 StorageUnit_p_store(0,battery)#12
<= -0.0
StorageUnit_fix_p_store_upper(1,battery)#29:
+1.0 StorageUnit_p_store(1,battery)#13
<= -0.0
StorageUnit_fix_p_store_upper(2,battery)#30:
+1.0 StorageUnit_p_store(2,battery)#14
<= -0.0
StorageUnit_fix_p_store_upper(3,battery)#31:
+1.0 StorageUnit_p_store(3,battery)#15
<= -0.0
StorageUnit_fix_state_of_charge_lower(0,battery)#32:
+1.0 StorageUnit_state_of_charge(0,battery)#16
>= -0.0
StorageUnit_fix_state_of_charge_lower(1,battery)#33:
+1.0 StorageUnit_state_of_charge(1,battery)#17
>= -0.0
StorageUnit_fix_state_of_charge_lower(2,battery)#34:
+1.0 StorageUnit_state_of_charge(2,battery)#18
>= -0.0
StorageUnit_fix_state_of_charge_lower(3,battery)#35:
+1.0 StorageUnit_state_of_charge(3,battery)#19
>= -0.0
StorageUnit_fix_state_of_charge_upper(0,battery)#36:
+1.0 StorageUnit_state_of_charge(0,battery)#16
<= -0.0
StorageUnit_fix_state_of_charge_upper(1,battery)#37:
+1.0 StorageUnit_state_of_charge(1,battery)#17
<= -0.0
StorageUnit_fix_state_of_charge_upper(2,battery)#38:
+1.0 StorageUnit_state_of_charge(2,battery)#18
<= -0.0
StorageUnit_fix_state_of_charge_upper(3,battery)#39:
+1.0 StorageUnit_state_of_charge(3,battery)#19
<= -0.0
Bus_nodal_balance(0,system)#40:
+1.0 Generator_p(0,coal)#0
+1.0 Generator_p(0,gas)#1
+1.0 StorageUnit_p_dispatch(0,battery)#8
-1.0 StorageUnit_p_store(0,battery)#12
= 30.0
Bus_nodal_balance(1,system)#41:
+1.0 Generator_p(1,coal)#2
+1.0 Generator_p(1,gas)#3
+1.0 StorageUnit_p_dispatch(1,battery)#9
-1.0 StorageUnit_p_store(1,battery)#13
= 80.0
Bus_nodal_balance(2,system)#42:
+1.0 Generator_p(2,coal)#4
+1.0 Generator_p(2,gas)#5
+1.0 StorageUnit_p_dispatch(2,battery)#10
-1.0 StorageUnit_p_store(2,battery)#14
= 30.0
Bus_nodal_balance(3,system)#43:
+1.0 Generator_p(3,coal)#6
+1.0 Generator_p(3,gas)#7
+1.0 StorageUnit_p_dispatch(3,battery)#11
-1.0 StorageUnit_p_store(3,battery)#15
= 80.0
StorageUnit_energy_balance(0,battery)#44:
-1.0 StorageUnit_state_of_charge(0,battery)#16
-1.1111111111111112 StorageUnit_p_dispatch(0,battery)#8
+0.9 StorageUnit_p_store(0,battery)#12
= -0.0
StorageUnit_energy_balance(1,battery)#45:
-1.0 StorageUnit_state_of_charge(1,battery)#17
-1.1111111111111112 StorageUnit_p_dispatch(1,battery)#9
+0.9 StorageUnit_p_store(1,battery)#13
+1.0 StorageUnit_state_of_charge(0,battery)#16
= -0.0
StorageUnit_energy_balance(2,battery)#46:
-1.0 StorageUnit_state_of_charge(2,battery)#18
-1.1111111111111112 StorageUnit_p_dispatch(2,battery)#10
+0.9 StorageUnit_p_store(2,battery)#14
+1.0 StorageUnit_state_of_charge(1,battery)#17
= -0.0
StorageUnit_energy_balance(3,battery)#47:
-1.0 StorageUnit_state_of_charge(3,battery)#19
-1.1111111111111112 StorageUnit_p_dispatch(3,battery)#11
+0.9 StorageUnit_p_store(3,battery)#15
+1.0 StorageUnit_state_of_charge(2,battery)#18
= -0.0


bounds

-inf <=  Generator_p(0,coal)#0 <= +inf
-inf <=  Generator_p(0,gas)#1 <= +inf
-inf <=  Generator_p(1,coal)#2 <= +inf
-inf <=  Generator_p(1,gas)#3 <= +inf
-inf <=  Generator_p(2,coal)#4 <= +inf
-inf <=  Generator_p(2,gas)#5 <= +inf
-inf <=  Generator_p(3,coal)#6 <= +inf
-inf <=  Generator_p(3,gas)#7 <= +inf
-inf <=  StorageUnit_p_dispatch(0,battery)#8 <= +inf
-inf <=  StorageUnit_p_dispatch(1,battery)#9 <= +inf
-inf <=  StorageUnit_p_dispatch(2,battery)#10 <= +inf
-inf <=  StorageUnit_p_dispatch(3,battery)#11 <= +inf
-inf <=  StorageUnit_p_store(0,battery)#12 <= +inf
-inf <=  StorageUnit_p_store(1,battery)#13 <= +inf
-inf <=  StorageUnit_p_store(2,battery)#14 <= +inf
-inf <=  StorageUnit_p_store(3,battery)#15 <= +inf
-inf <=  StorageUnit_state_of_charge(0,battery)#16 <= +inf
-inf <=  StorageUnit_state_of_charge(1,battery)#17 <= +inf
-inf <=  StorageUnit_state_of_charge(2,battery)#18 <= +inf
-inf <=  StorageUnit_state_of_charge(3,battery)#19 <= +inf
end
