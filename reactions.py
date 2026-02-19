import matplotlib.pyplot as plt
import numpy as np 
def st_calculator(iron_m, scrap_m, targ_grade):
    prices = {'iron': 450, 'scrap': 300, 'izvest': 100, 'elect_kwh': 0.12, 'carbon_st': 800, 'nerzaveush_st': 2500,'ferro_chrome': 2000, 'nickel': 18000}
    # примеси в чугуне
    c_burn = iron_m * 0.043  # 4.3% углерода
    si_mn_loss = iron_m * 0.012  # 1.2% (кремний+марганец) в шлак
    #расчет легирования 
    add_mass = 0
    splav_cost = 0
    if targ_grade == 'nerzaveush_st':
        cr_needed = (iron_m + scrap_m) * 0.18
        ni_needed = (iron_m + scrap_m) * 0.08
        add_mass = cr_needed + ni_needed
        splav_cost = (cr_needed * prices['ferro_chrome']) + (ni_needed * prices['nickel'])
    #масса стали
    st_mass = (iron_m +scrap_m +add_mass)-c_burn-si_mn_loss
    slag_mass =si_mn_loss*2.5 
    #затраты
    energy_potreb = st_mass*450
    energy_cost = energy_potreb *prices['elect_kwh']
    material_cost = (iron_m * prices['iron'])+(scrap_m*prices['scrap'])
    total_cost = material_cost+ splav_cost + energy_cost + (slag_mass * prices)
    price_ton = prices['nerzaveush_st'] if targ_grade == 'nerzaveush_st' else prices['carbon_st']
    doxod = st_mass * price_ton
    vgoda = doxod - total_cost
    return {'mass': {'Сталь': st_mass,'Шлак': slag_mass,'Газ': c_burn},'fin': {'затраты': total_cost, 'доход': doxod, 'прибыль': vgoda},'энергия': energy_potreb,'grade': targ_grade}


result = st_calculator(iron_m=100, scrap_m=30, targ_grade='nerzaveush_st')
fig, (pl1, pl2) = plt.subplots(1, 2, figsize=(15, 7))
plt.style.use('dark_background')
m_data = result['mass']
pl1.b(m_data.keys(), m_data.values(), color=["#515354", "#f3e6b2", "#fe5a48"])
pl1.set_title(f"Выход продукции ({result['grade'].upper()})", fontsize=15),pl1.set_ylabel("Тонн")
#Финанс результат
f_data = result['fin']
bs = pl2.bar(f_data.keys(), f_data.values(), color=["#f6bf8f", "#cffee3", "#b7fef0"])
pl2.set_title("Эконом", fontsize=15),pl2.set_ylabel("Рублей")
for b in bs:
    height = b.get_height()
    pl2.text(b.get_x() + b.get_width()/2.,height,f'${int(height):,}',h='center',va='bottom',color='white')
sum = (f"Тип стали: {result['grade'].upper()}\n" f"Затрачено энергии: {int(result['energy']):,} кВт⋅ч\n" f"Выгода: {round((result['fin']['Прибыль']/result['fin']['Затраты'])*100, 1)}%")
plt.figtext(0.5, 0.02, sum, h="center", fontsize=12, box={"facecolor":"white", "alpha":0.2, "pad":10})
plt.tight_layout(rect=[0, 0.05, 1, 0.95])
plt.savefig('Reaction.png')