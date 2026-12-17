import faiss

# Load the index file
index = faiss.read_index("faiss.index")

# 1. Print summary info
print("Index type:", type(index))
print("Total vectors stored:", index.ntotal)
print("Vector dimension:", index.d)

# 2. Print the first vector's numbers (if available)
if index.ntotal > 0:
    try:
        vector = index.reconstruct(0)
        print("First vector (first 10 values):", vector[:10])
    except Exception as e:
        print("Could not extract raw vector:", e)
