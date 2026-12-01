.section .data
    message:
        .string "Hello, World!\n"

.section .text
    .global _start

_start:
    # Write message to the terminal
    mov $1, %rax          # System call: write
    mov $1, %rdi          # File descriptor: stdout
    mov $message, %rsi    # Address of message
    mov $14, %rdx         # Message length
    syscall

    # Exit program
    mov $60, %rax         # System call: exit
    mov $0, %rdi          # Exit status: 0
    syscall
