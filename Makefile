# Makefile for MEMRISTIVE LEDGER SEED v0
# Host build + tests; cross builds for ARM Cortex-M4 and RISC-V RV32IMC.

CC      ?= gcc
CC_ARM   = arm-none-eabi-gcc
CC_RV    = riscv64-unknown-elf-gcc

CFLAGS_COMMON = -Os -Wall -Wextra -std=c11 -ffunction-sections -fdata-sections
CFLAGS_ARM = $(CFLAGS_COMMON) -mcpu=cortex-m4 -mthumb -mfloat-abi=soft
CFLAGS_RV  = $(CFLAGS_COMMON) -march=rv32imc -mabi=ilp32

SRC     = book_kernel.c
CLAIMED = 112
HEAD    = $(shell cat HEAD)

all: book_kernel

book_kernel: $(SRC)
	$(CC) $(CFLAGS_COMMON) $< -o $@

# 32-bit host build: proves the kernel has no 64/128-bit type it secretly needs
book_kernel32: $(SRC)
	$(CC) $(CFLAGS_COMMON) -m32 $< -o $@

ledger_arm.o: $(SRC)
	$(CC_ARM) $(CFLAGS_ARM) -c $< -o $@

ledger_rv.o: $(SRC)
	$(CC_RV) $(CFLAGS_RV) -c $< -o $@

test: book_kernel
	sh tests/run.sh ./book_kernel $(CLAIMED) $(HEAD)

test32: book_kernel32
	sh tests/run.sh ./book_kernel32 $(CLAIMED) $(HEAD)

clean:
	rm -f book_kernel book_kernel32 *.o *.elf tests/tampered.txt
