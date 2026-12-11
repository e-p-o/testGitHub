package main

import "fmt"

// fib returns the n-th Fibonacci number (fib(0) = 0, fib(1) = 1).
// It uses an iterative approach, so it runs in O(n) time and O(1) space.
func fib(n int) uint64 {
	if n < 2 {
		return uint64(n)
	}
	var a, b uint64 = 0, 1
	for i := 2; i <= n; i++ {
		a, b = b, a+b
	}
	return b
}

func main() {
	for i := 0; i <= 10; i++ {
		fmt.Printf("fib(%d) = %d\n", i, fib(i))
	}
	fmt.Printf("fib(50) = %d\n", fib(50))
}
