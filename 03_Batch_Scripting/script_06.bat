@echo off

@REM  set

goto :displayname

:displayname
setlocal
set /P name=Enter your name  
echo Your Name is %name%
endlocal

set /P number=Enter number
echo Your Number is %number%

goto :eof
