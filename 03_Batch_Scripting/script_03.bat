@echo off

@REM  Mathematical Expression
set /a result=10+5
echo Addition: %result%

set /a result=10-5
echo Subtraction: %result%

set /a result=10*5
echo Multiplication: %result%

set /a result=10/5
echo Division: %result%

set /a result=10%%3
echo Modulo: %result%

@REM  Input

echo Enter First Number
set /P Number1=

echo Enter Second Number
set /P Number2=

set /A result=%Number1%+%Number2%

echo Addition %result%

@REM  Get help:
help

pause
