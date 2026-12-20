# Ferrers extension growth

A dependency-free Python module for counting linear extensions of Ferrers
diagrams (equivalently, standard Young tableaux) and comparing the sizes of
their extension sets when several incomparable corner cells are added at once.

```python
>>> from ferrers_growth import count, corner_growth
>>> count([3, 2])
5
>>> corner_growth([3, 1], [3, 2, 1])
Fraction(16, 3)
 
```

Shapes are nonincreasing nonnegative row lengths; trailing zeros are accepted.
The ratio routine requires a containment with at most one new cell per row
and per column. It returns an exact reduced fraction and never subtracts two
large approximate log-factorials.

For r padded rows with lengths (w_i), put (a_i=w_i+r-i-1), with zero-based
indices. The factorial-Vandermonde form of the hook-length formula is

```
count(w) = (sum w)! * product_{i<j}(a_i-a_j) / product_i(a_i!).
```

Increasing selected (a_i) by one changes only the selected factorial terms
and Vandermonde factors between a selected and an unselected row. For (B)
new corners among (R) rows this uses (O(RB)) arithmetic factors; integer and
fraction bit costs depend on input size. The ordinary count routine uses the
full product. This is intended for exact moderate-size computations, not
huge tableaux with millions of cells.

The independent test oracle recursively removes any last corner for small
diagrams and compares both counts and growth. Run `python -m unittest -v` and
`python -m doctest README.md`.
