@echo off

@REM  dir c:\windows

@REM  :function1
@REM  echo This is 1st function

@REM  :function2
@REM  echo This is 2nd function

@REM  call :function1
@REM  call :function2

goto :function3

:function1
    echo This is 1st function

:function2
    echo This is 2nd function
exit /B 0

:function3
    echo This is 3rd function
    call :function1


pause
