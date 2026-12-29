#include <stdio.h>

/* Print the numbers from 1 to n, one per line */
void print_up_to(int n)
{
    int i;

    for (i = 1; i <= n; i++)
    {
        printf("%d\n", i);
    }
}

int main(void)
{
    print_up_to(5);
    return (0);
}
