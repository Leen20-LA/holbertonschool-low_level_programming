# AI Memory Visualizer Analysis

## Program 1: `stack_vs_heap.c`

### Original Code:
```c
#include <stdio.h>
#include <stdlib.h>

void process_data()
{
    int local_var = 42;
    int *heap_ptr = malloc(sizeof(int));
    *heap_ptr = 100;
    
    printf("Local: %d, Heap: %d\n", local_var, *heap_ptr);
    free(heap_ptr);
}

int main()
{
    process_data();
    return (0);
}
