#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>
#include <string.h>



int main(void) {
	int a, b;
	scanf("%d %d", &a, &b);
	if (a > b) {
		printf(">");
	} else if (b > a) {
		printf("<");
	} else {
		printf("==");
	}
}