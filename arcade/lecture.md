---
marp: true
theme: default
paginate: true
---

# Structure-of-Arrays vs Array-of-Structs

Why data layout matters for performance (especially with NumPy)

---

## The Core Idea

Two ways to store particle data:

- **Array-of-Structs (AoS)** → list of objects  
- **Structure-of-Arrays (SoA)** → separate arrays per field  

This choice affects:
- Speed
- Cache usage
- Vectorization

---

## Array-of-Structs (AoS)

```python
particles = [Particle(x, y, vx, vy) for _ in range(N)]
```

Each particle:

```python
Particle → {x, y, vx, vy}
```

---

## Why AoS is Slow

* Memory is **scattered**
* CPU must **chase pointers**
* Poor **cache locality**
* No **vectorization**
* Python attribute access is **slow**

---

## Structure-of-Arrays (SoA)

```python
self.x  = np.zeros(N, dtype=np.float32)
self.vx = np.zeros(N, dtype=np.float32)
```

Memory layout:

```
x:  [x1, x2, x3, x4, ...]
vx: [v1, v2, v3, v4, ...]
```

---

## Why SoA is Fast

* **Contiguous memory**
* **Cache-friendly**
* Enables **vectorization**
* No Python loops

```python
self.x += self.vx * dt
```

---

## Why NumPy Loves SoA

NumPy is optimized for:

* Large arrays
* Same operation on many values

SoA fits perfectly
AoS does not

---

## SIMD: Hardware Parallelism

Modern CPUs (like Apple Silicon) use:

**SIMD = Single Instruction, Multiple Data**

Instead of:

```python
x1 += v1
x2 += v2
x3 += v3
x4 += v4
```

SIMD does:

```python
[x1, x2, x3, x4] += [v1, v2, v3, v4]
```

---

## Why `float32` Matters

SIMD registers have fixed size (e.g., 128-bit)

* 4 × float32 (32-bit)
* 2 × float64 (64-bit)

`float32` = more values processed at once
Better performance on Apple Silicon

---

## Intuition

Think of spreadsheets:

* AoS → each row stored separately 
* SoA → each column is continuous 

Continuous data = faster computation

---

## When to Use Each

### Use SoA when:

* Doing heavy numerical computation
* Using NumPy
* Performance matters

### Use AoS when:

* You want clean OOP design
* Performance is not critical

---

## Takeaway

**Data layout = performance**

* AoS → flexible but slow
* SoA → simple but fast

For numerical work:
Always prefer Structure-of-Arrays

