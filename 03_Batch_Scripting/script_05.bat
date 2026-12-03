@echo off

goto :userinput

:main
echo Your number is %~1 and %~2
goto :eof

:userinput
set /P Number1=Enter first Number  
set /P Number2=Enter Second Number  
call :main %Number1% %Number2%

pause
