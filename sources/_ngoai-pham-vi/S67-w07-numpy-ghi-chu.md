<!-- source: S67 | 02-THUC-HANH-LAB/Code-mau/W07_numpy-ghi-chu.txt -->
# [S67] W07_numpy-ghi-chu.txt

import numpy as np
scores = np.array([1, 2, 3, 4]);  
mean=np.mean(scores)
std=np.std(scores)
normalized_data = (scores - mean) / std; print(normalized_data)
