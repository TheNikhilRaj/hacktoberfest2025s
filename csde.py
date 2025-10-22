# Python Code to count the subarrays having exactly
# k distinct elements by exploring all subarrays

def exactlyK(arr, k):
    n = len(arr)
    res = 0

    # Iterate over all subarrays arr[i...j]
    for i in range(n):

        # Set to count distinct elements
        st = set()

        for j in range(i, n):
            st.add(arr[j])

            # If count of distinct elements > k, then
            # don't extend the subarray further
            if len(st) > k:
                break
            if len(st) == k:
                res += 1

    return res

if __name__ == "__main__":
	arr = [1, 2, 2, 3]
	k = 2
	print(exactlyK(arr, k))
