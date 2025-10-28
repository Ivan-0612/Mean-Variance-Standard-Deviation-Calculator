import numpy as np

def calculate(lst):
    if len(lst) != 9:
        raise ValueError("List must contain nine numbers.")
    
    lst = np.array(lst).reshape(3, 3)

    calculations = {
        'mean': [list(lst.mean(axis=0)), list(lst.mean(axis=1)), lst.mean()],
        'variance': [list(lst.var(axis=0)), list(lst.var(axis=1)), lst.var()],
        'standard deviation': [list(lst.std(axis=0)), list(lst.std(axis=1)), lst.std()],
        'max': [list(lst.max(axis=0)), list(lst.max(axis=1)), lst.max()],
        'min': [list(lst.min(axis=0)), list(lst.min(axis=1)), lst.min()],
        'sum': [list(lst.sum(axis=0)), list(lst.sum(axis=1)), lst.sum()]
    }

    return calculations

print(calculate([0,1,2,3,4,5,6,7,8]))