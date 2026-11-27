@CHCP 65001 > NUL
@ECHO OFF

SET PS1=Python315
SET PROMPT=$e[0;33m$c%PS1%$f$s$e[0;32m$p$g$e[m$s

ECHO Entorno Python
ECHO ==============
ECHO.

REM SET ruta=%~dp0
REM SET ruta=%ruta:~0,-1%

REM SET PATH=%ruta%\python315;%ruta%\python315;%PATH%
REM SET PATH=%ProgramFiles%\varios;%PATH%

python --version

ECHO.
ECHO PATH=%PATH%
ECHO.
