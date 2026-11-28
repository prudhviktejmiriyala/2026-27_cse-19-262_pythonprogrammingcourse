dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"d": 4, "e": 5}

print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)

merged_dict = dict1.copy()

merged_dict.update(dict2)

print("\nMerged Dictionary:")
print(merged_dict)

print("\nOriginal Dictionaries After Merge:")
print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)
