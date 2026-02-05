import numpy as np # pyright: ignore[reportMissingImports]

arr1 = np.random.randint(256, size=(100, 100))

# print(arr1[0:25, 0:25])
# print(arr1[-1:-25, -1:-25])
# print(arr1[::10, ::10])

arr2 = np.random.uniform(low=-50.0, high=50.0, size=(50, 50))
# print(arr2[arr2>10])
# print(arr2[np.logical_and(arr2 < 24, arr2 > 18)])
# print(arr2[::50])
