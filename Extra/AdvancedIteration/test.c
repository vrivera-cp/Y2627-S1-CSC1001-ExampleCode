#include <stdio.h>
#include <stdlib.h>
#include <error.h>

int main(void) {
    malloc(99999999999999);
    perror("Hello");

    return 0;
}
