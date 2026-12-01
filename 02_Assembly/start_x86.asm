section .data
    num1 db 5
    num2 db 3

section .text
    global _start

_start:
    mov al, [num1]    ; Load 5 into AL
    add al, [num2]    ; Add 3 to AL

    ; Result: AL = 8
