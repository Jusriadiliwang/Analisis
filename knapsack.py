# Data Kasus Tim Penelitian Ekspedisi Gunung Karst
items = ["A","B","C","D","E","F","G","H","I","J"]
names = [
    "Sensor Kualitas Udara",  
    "Kamera Spektral",         
    "Alat Ukur pH Tanah",      
    "Drone Pemetaan Mini",     
    "Power Bank Surya",       
    "GPS Presisi Tinggi",      
    "Kit Sampel Batuan",      
    "Radio Komunikasi",       
    "Laptop Lapangan",         
    "Lampu LED Tahan Air"     
]

weights = [3, 5, 4, 6, 2, 2, 7, 3, 4, 2]   # berat (kg)
profits = [18,30,22,40,18,15,28,20,26,14] # nilai manfaat
W = 25                                     # kapasitas maksimal (kg)

n = len(items)

dp = [[0] * (W + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(1, W + 1):
        if weights[i - 1] > w:
            dp[i][w] = dp[i - 1][w]
        else:
            dp[i][w] = max(
                dp[i - 1][w],                       
                profits[i - 1] + dp[i - 1][w - weights[i - 1]]  
            )

max_profit = dp[n][W]

selected_idx = []
w = W
for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:
        selected_idx.append(i - 1)
        w -= weights[i - 1]

selected_idx.reverse()

selected_items = [items[i] for i in selected_idx]
selected_names = [names[i] for i in selected_idx]
total_weight = sum(weights[i] for i in selected_idx)

print("Nilai maksimum :", max_profit)
print("Total berat    :", total_weight, "kg")
print("Item terpilih  :")
for code, name in zip(selected_items, selected_names):
    print(code, "-", name)