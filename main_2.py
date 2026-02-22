import numpy as np


conversions = np.array([50, 65, 80, 45, 70, 90, 55, 85, 60, 75])


median = np.median(conversions)
variance = np.var(conversions)
std = np.std(conversions)

print(f"Медіана: {median}")
print(f"Дисперсія: {variance}")
print(f"Стандартне відхилення: {std}")


rand_uniform = np.random.rand(5)

rand_integers = np.random.randint(10, 100, size=5)

rand_floats = np.random.random_sample(5) * 100

rand_normal = np.random.normal(60, 10, size=5)


combined_array = np.concatenate([conversions, rand_uniform, rand_integers, rand_floats, rand_normal])


total_mean = np.mean(combined_array)

print(f"Середнє значення об'єднаного масиву: {total_mean}")
if total_mean > 2000:
    print("Середнє значення більше за 2000: Так")
else:
    print("Середнє значення більше за 2000: Ні")
