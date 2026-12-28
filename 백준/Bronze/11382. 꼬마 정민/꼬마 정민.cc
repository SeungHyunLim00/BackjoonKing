#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>
#include <string.h>



int main(void) {
	long long a, b, c;
	scanf("%lld %lld %lld", &a, &b, &c);
	long long res = (long long)(a + b + c) ;	
	printf("%lld\n", res);
}