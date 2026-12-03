@echo off

set filename=dir
echo filename: %filename%

echo Your Current directory files are %filename%

:: this is echo command <- comment
@REM  <- comment
echo Hello world

@echo off

echo below is the CMD path
echo %ComSpec%

@echo off

set statement1=This is first statement

set statement2=This is second statement

echo %statement1% %statement2% This is third statement

pause
