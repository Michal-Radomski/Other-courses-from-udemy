@echo off

set /a number=10

if %number%==10 (
    echo The number is 10
) else (
    echo The number is not 10
)

pause

@echo off

set /a age=20

if %age% GTR 18 (
    echo You are an adult.
) else (
    echo You are not an adult.
)

pause
