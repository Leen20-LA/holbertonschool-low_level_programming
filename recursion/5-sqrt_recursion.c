#include "main.h"

/**
 * find_sqrt - finds the natural square root of a number using recursion
 * @n: the number to find the square root of
 * @i: the current guess for the square root
 *
 * Return: the natural square root, or -1 if none exists
 */
int find_sqrt(int n, int i)
{
	if (i * i == n)
	{
		return (i);
	}

	if (i * i > n)
	{
		return (-1);
	}

	return (find_sqrt(n, i + 1));
}

/**
 * _sqrt_recursion - returns the natural square root of a number
 * @n: the number to find the square root of
 *
 * Return: the natural square root, or -1 if none exists
 */
int _sqrt_recursion(int n)
{
	if (n < 0)
	{
		return (-1);
	}

	return (find_sqrt(n, 0));
}
