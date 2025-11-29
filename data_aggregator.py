from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
import math
import uvicorn

import numpy as np


app = FastAPI()


class FactorialInput(BaseModel):
    number: int


class PrimesInput(BaseModel):
    start: int
    end: int


class MatrixInput(BaseModel):
    size: int


class ArrayStatsInput(BaseModel):
    array: List[float]


@app.post("/calculate/factorial/")
async def calculate_factorial(data: FactorialInput):
    num = data.number

    if num < 0 or num > 1000:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Число має бути у діапазоні від '0' до '1000'")

    return {"Номер": num, "factorial": math.factorial(num)}


@app.post("/calculate/primes")
def calculate_primes(data: PrimesInput):
    start, end = data.start, data.end
    if start > end or start < 0:
        raise HTTPException(status_code=400, detail="Недійсний діапазон")
    sieve = [True] * (end + 1)
    sieve[0:2] = [False, False]
    for i in range(2, int(end**0.5) + 1):
        if sieve[i]:
            sieve[i*i:end+1:i] = [False] * len(range(i*i, end+1, i))
    primes = [i for i in range(start, end + 1) if sieve[i]]
    return {"start": start, "end": end, "primes": primes}


@app.post("/calculate/matrix-multiply")
def multiply_random_matrices(data: MatrixInput):
    n = data.size
    if n <= 0 or n > 500:
        raise HTTPException(status_code=400, detail="Розмір матриці має бути від 1 до 500")
    A = np.random.rand(n, n)
    B = np.random.rand(n, n)
    C = np.matmul(A, B)
    return {"size": n, "result_sample": C.tolist()[:3][:3]}


@app.post("/calculate/array-stats")
def array_statistics(data: ArrayStatsInput):
    arr = np.array(data.array)
    mean = np.mean(arr)
    median = np.median(arr)
    std = np.std(arr)
    return {"mean": mean, "median": median, "std_dev": std}


if __name__ == "__main__":
    uvicorn.run("data_aggregator:app")
