#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int a, b;

int main(void){
	scanf("%d %d", &a, &b);
	printf("%.10f", (double)a/b);
}