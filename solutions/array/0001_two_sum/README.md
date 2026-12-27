<h1 align= "center"> 0001 · Two Sum </h1>

[LeetCode 1](https://leetcode.com/problems/two-sum/) · **Easy** · Arrays · Hash maps

Given a list of integers and a target, return the **zero-based indices** of two different elements whose sum equals the target. Both implementations return `[]` when no pair exists.

```python
two_sum([3, 2, 4], 6)  # [1, 2] because 2 + 4 = 6
two_sum([3, 3], 6)     # [0, 1] because the two 3s occupy different positions
```

## Two approaches

| Implementation | How it finds a pair | Time | Extra space |
| --- | --- | --- | --- |
| [Brute force](./brute_force.py) | For each index, check every later index. | O(n²) worst case | O(1) |
| [One-pass hash map](./hash_map.py) | Look up the missing value among earlier elements. | O(n) average | O(n) |

The hash map is my default for unsorted input. It trades memory for fewer comparisons. Brute force is useful as a simple reference implementation when checking small inputs.

## Trace the hash map

For `nums = [3, 2, 4]` and `target = 6`, the dictionary maps each previously seen value to its index.

| Index | Value | Needed | Dictionary before lookup | Action |
| ---: | ---: | ---: | --- | --- |
| 0 | 3 | 3 | `{}` | Store `3 → 0` |
| 1 | 2 | 4 | `{3: 0}` | Store `2 → 1` |
| 2 | 4 | 2 | `{3: 0, 2: 1}` | Return `[1, 2]` |

**Why look up the complement first?** At index 0, the value 3 is its own complement. Storing it before checking would allow the algorithm to use index 0 twice.

## Related problems

The [variants module](../two_sum_variants.py) changes the question. Compare the first three rows using the same input, `[1, 1, 2, 3]`, with target `4`.

| Function | What it returns | Example result |
| --- | --- | --- |
| `two_sum_sorted` | One pair of **one-based positions** in ascending input | `[1, 4]` |
| `two_sum_count_pairs` | Number of distinct index pairs | `2` |
| `two_sum_all_pairs` | Unique value pairs | `[[1, 3]]` |
| `four_sum` | Unique value quadruplets, using target **7** for this example | `[[1, 1, 2, 3]]` |

Each 1 can pair with the 3, so there are two index pairs but only one value pair. The all-pairs function sorts its input in place. Pass `nums.copy()` to preserve the original order.

## Run the tests

From the repository root, install the dependencies once and run the focused suites.

```powershell
python -m pip install -r requirements.txt
python -m pytest solutions/array/0001_two_sum/test_two_sum.py -v
python -m pytest solutions/array/test_two_sum_variants.py -v
```

The [classic test suite](./test_two_sum.py) runs five cases against both implementations, for **10 expected test runs**. The [variant tests](../test_two_sum_variants.py) are separate.

| Input | Target | Expected indices | Coverage |
| --- | ---: | --- | --- |
| `[2, 7, 11, 15]` | 9 | `[0, 1]` | First pair matches |
| `[3, 2, 4]` | 6 | `[1, 2]` | Skip a self-match |
| `[3, 3]` | 6 | `[0, 1]` | Equal values at different indices |
| `[]` | 5 | `[]` | Empty input |
| `[1, 2, 3]` | 10 | `[]` | No matching pair |

For inputs with multiple valid answers, the two algorithms may find different pairs. A test for that case should check that the indices are distinct, in bounds, and refer to values that sum to the target.


