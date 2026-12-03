@echo off

for /L %%i in (1,1,5) do (
    echo Number: %%i
)

pause

@echo off

for /L %%i in (0,2,10) do (
    echo Number: %%i
)

pause

@echo off

for %%i in (Apple Banana Orange Grape) do (
    echo Fruit: %%i
)

pause

@echo off

for /L %%i in (1,1,10) do (
    if %%i GTR 5 (
        echo %%i is greater than 5
    ) else (
        echo %%i is 5 or less
    )
)

pause

@echo off

set /a sum=0

for /L %%i in (1,1,5) do (
    set /a sum+=%%i
)

echo Total sum: %sum%

pause
