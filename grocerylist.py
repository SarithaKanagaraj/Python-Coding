# ================================
# GROCERY COST COMPARISON TOOL
# ================================

# ---------- PART 1: what did this week's shop cost per person? ----------
rice_price = 12            # (given)
milk_price = 4             # (given)
fruit_price = 8            # (given)
number_of_baskets = 2      # (given)
family_members = 4         # (given)

# Add the three prices first, then multiply by the baskets, then divide by the family.
cost_per_person = ((rice_price + milk_price + fruit_price) * number_of_baskets) / family_members

# ---------- PART 2: can the items be shared equally? ----------
# Ask for total_items and people. Wrap both in int().
total_items = int(input("Enter total items: "))
people = int(input("Enter number of people: "))
if total_items % people == 0:
    print("The items can be shared equally.")
else:
    leftover = total_items % people
    print(f"They do not divide equally. There are {leftover} left over.")

weekly_average = 72.5      
store_a_average = 70       
store_b_average = 75       
store_c_average = 80       
if weekly_average < store_a_average and weekly_average < store_b_average and weekly_average < store_c_average:
    verdict = "cheaper than all three stores"
elif weekly_average > store_a_average and weekly_average > store_b_average and weekly_average > store_c_average:
    verdict = "more expensive than all three stores"
else:
    verdict = "somewhere in between the three stores"

print("\n=== SUMMARY ===")                                   
print("Cost per person this week:", cost_per_person)         
print("Weekly average           :", weekly_average)          
print("Verdict                  :", verdict)        