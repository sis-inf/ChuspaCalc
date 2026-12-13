<#
.SYNOPSIS
    Instala y diagnostica el entorno de desarrollo de ChuspaCalc en Windows.

.DESCRIPTION
    Equivalente en PowerShell de los scripts de verificacion de scripts/*.sh.
    Realiza, en orden:
      1. Busca un Python >= 3.10.
      2. Crea el entorno virtual .venv si no existe.
      3. Instala el paquete con: pip install -e ".[dev]".
      4. Comprueba que PySide6 se pueda importar.
      5. Cuenta las herramientas que descubre el registry.
      6. Ejecuta: python -m chuspacalc version.

    Todo se instala dentro de .venv. El script no activa el entorno virtual, no
    modifica variables de entorno (ni de sesion ni del sistema), no cambia la
    politica de ejecucion y no instala nada fuera de .venv.

.PARAMETER SoloVerificar
    Solo diagnostica: no crea .venv ni instala nada. Los pasos que dependen de
    un entorno que no existe se informan como FALTA.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\scripts\instalar-entorno.ps1

    Instala y diagnostica. La politica Bypass se aplica solo a este proceso.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\scripts\instalar-entorno.ps1 -SoloVerificar

    Solo diagnostica el entorno existente, sin modificar nada.

.NOTES
    Codigos de salida: 0 si todas las comprobaciones pasan; 1 si alguna falla.
    El archivo usa solo caracteres ASCII para que Windows PowerShell 5.1 lo lea
    bien aunque no tenga marca BOM.
#>
[CmdletBinding()]
param(
    [switch]$SoloVerificar
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$VersionMinima = [version]'3.10'
$RaizRepo = Split-Path -Parent $PSScriptRoot
$DirVenv = Join-Path $RaizRepo '.venv'

# Windows PowerShell 5.1 no define $IsWindows; solo existe en Windows.
$EsWindows = ($PSVersionTable.PSVersion.Major -lt 6) -or $IsWindows
if ($EsWindows) {
    $PythonVenv = Join-Path $DirVenv 'Scripts\python.exe'
} else {
    $PythonVenv = Join-Path $DirVenv 'bin/python'
}

# Resultado de cada paso: Estado es OK, FALTA o ERROR.
$Resumen = [ordered]@{}
$Fallos = 0

function Invoke-Nativo {
    # Ejecuta un programa externo y devuelve su codigo de salida y su texto.
    # Se usa 'Continue' dentro de la funcion porque, con 'Stop', Windows
    # PowerShell 5.1 trata cualquier texto en stderr como error terminante.
    param(
        [Parameter(Mandatory)][string]$Exe,
        [string[]]$Argumentos = @()
    )
    $ErrorActionPreference = 'Continue'
    $salida = & $Exe @Argumentos 2>&1
    $codigo = $LASTEXITCODE
    $lineas = @($salida | ForEach-Object { $_.ToString() })
    return [pscustomobject]@{
        Codigo = $codigo
        Lineas = $lineas
        Texto  = ($lineas -join [Environment]::NewLine)
    }
}

function Write-Paso {
    param([string]$Titulo)
    Write-Host ''
    Write-Host "== $Titulo" -ForegroundColor Cyan
}

function Set-Resultado {
    param([string]$Clave, [string]$Estado, [string]$Detalle)
    $script:Resumen[$Clave] = "{0,-6} {1}" -f $Estado, $Detalle
    if ($Estado -ne 'OK') { $script:Fallos++ }
}

function Get-VersionPython {
    # Devuelve la version de un interprete, o $null si no se puede ejecutar
    # (por ejemplo, el acceso directo falso de la Microsoft Store).
    param([string]$Exe, [string[]]$Prefijo = @())
    $r = Invoke-Nativo -Exe $Exe -Argumentos ($Prefijo + @(
            '-c', "import sys; print('%d.%d.%d' % sys.version_info[:3])"))
    if ($r.Codigo -ne 0) { return $null }
    $ultima = $r.Lineas | Select-Object -Last 1
    if ($ultima -notmatch '^\d+\.\d+\.\d+$') { return $null }
    return [version]$ultima
}

function Find-Python {
    # Busca un Python >= 3.10. Prefiere versiones que el CI prueba (3.10-3.12).
    $candidatos = @(
        @{ Exe = 'py';      Prefijo = @('-3.12') },
        @{ Exe = 'py';      Prefijo = @('-3.11') },
        @{ Exe = 'py';      Prefijo = @('-3.10') },
        @{ Exe = 'python';  Prefijo = @() },
        @{ Exe = 'python3'; Prefijo = @() },
        @{ Exe = 'py';      Prefijo = @('-3') }
    )
    foreach ($c in $candidatos) {
        if (-not (Get-Command $c.Exe -ErrorAction SilentlyContinue)) { continue }
        $v = Get-VersionPython -Exe $c.Exe -Prefijo $c.Prefijo
        if ($null -ne $v -and $v -ge $VersionMinima) {
            return [pscustomobject]@{ Exe = $c.Exe; Prefijo = $c.Prefijo; Version = $v }
        }
    }
    return $null
}

Push-Location $RaizRepo
try {
    Write-Host 'ChuspaCalc - instalacion y diagnostico del entorno'
    Write-Host "Repositorio: $RaizRepo"
    if ($SoloVerificar) {
        Write-Host 'Modo -SoloVerificar: no se crea .venv ni se instala nada.' -ForegroundColor Yellow
    }

# ---- 1. Python >= 3.10 ------------------------------------------------
    # Si .venv ya existe se verifica SU interprete (es el que usa el proyecto);
    # el Python del sistema solo hace falta si no existe .venv.
    Write-Paso "1. Python >= $VersionMinima"
    $python = Find-Python
    $versionVenv = $null
    if (Test-Path -LiteralPath $PythonVenv) {
        $versionVenv = Get-VersionPython -Exe $PythonVenv
    }

    if ($null -ne $versionVenv) {
        if ([version]$versionVenv -ge [version]$VersionMinima) {
            Set-Resultado 'Python' 'OK' "$versionVenv (en .venv)"
            Write-Host "Python $versionVenv en .venv."
        } else {
            Set-Resultado 'Python' 'ERROR' "$versionVenv en .venv es anterior a $VersionMinima; elimine .venv y vuelva a ejecutar"
            Write-Host "El Python de .venv ($versionVenv) es anterior a $VersionMinima." -ForegroundColor Red
        }
        if ($null -eq $python) {
            Write-Host 'No hay un Python en el PATH, pero no hace falta mientras exista .venv.'
        }
    } elseif ($null -ne $python) {
        $comando = (@($python.Exe) + $python.Prefijo) -join ' '
        Set-Resultado 'Python' 'OK' "$($python.Version) (comando: $comando)"
        Write-Host "Python $($python.Version) encontrado."
    } else {
        Set-Resultado 'Python' 'ERROR' "no se encontro Python $VersionMinima o superior en el PATH"
        Write-Host "No se encontro Python $VersionMinima o superior." -ForegroundColor Red
        Write-Host 'Instalelo desde https://www.python.org/downloads/ y vuelva a ejecutar el script.'
        Write-Host 'Si "python" abre la Microsoft Store, desactive el alias en:'
        Write-Host '  Configuracion > Aplicaciones > Configuracion avanzada de aplicaciones > Alias de ejecucion de aplicaciones.'
    }

    # ---- 2. Entorno virtual .venv -----------------------------------------
    Write-Paso '2. Entorno virtual .venv'
    $venvListo = Test-Path -LiteralPath $PythonVenv
    if ($venvListo) {
        Set-Resultado '.venv' 'OK' 'ya existe'
        Write-Host '.venv ya existe; no se vuelve a crear.'
    } elseif ($SoloVerificar) {
        Set-Resultado '.venv' 'FALTA' 'no existe (ejecute el script sin -SoloVerificar para crearlo)'
        Write-Host '.venv no existe.' -ForegroundColor Yellow
    } elseif ($null -eq $python) {
        Set-Resultado '.venv' 'ERROR' 'no se pudo crear porque falta Python'
    } elseif (Test-Path -LiteralPath $DirVenv) {
        Set-Resultado '.venv' 'ERROR' 'la carpeta .venv existe pero esta incompleta; eliminela y vuelva a ejecutar'
        Write-Host '.venv existe pero no contiene el interprete de Python.' -ForegroundColor Red
    } else {
        Write-Host 'Creando .venv ...'
        $r = Invoke-Nativo -Exe $python.Exe -Argumentos ($python.Prefijo + @('-m', 'venv', $DirVenv))
        if ($r.Codigo -ne 0 -or -not (Test-Path -LiteralPath $PythonVenv)) {
            Set-Resultado '.venv' 'ERROR' 'fallo la creacion'
            Write-Host $r.Texto
        } else {
            $venvListo = $true
            Set-Resultado '.venv' 'OK' 'creado'
            Write-Host '.venv creado.'
        }
    }

    # ---- 3. Instalacion del paquete ---------------------------------------
    Write-Paso '3. Instalacion: pip install -e ".[dev]"'
    if ($SoloVerificar) {
        Write-Host 'Omitido por -SoloVerificar.'
        $r = if ($venvListo) {
            Invoke-Nativo -Exe $PythonVenv -Argumentos @('-c', 'import chuspacalc')
        } else { $null }
        if ($null -eq $r) {
            Set-Resultado 'Paquete' 'FALTA' 'no hay .venv donde comprobarlo'
        } elseif ($r.Codigo -eq 0) {
            Set-Resultado 'Paquete' 'OK' 'chuspacalc se puede importar desde .venv'
        } else {
            Set-Resultado 'Paquete' 'FALTA' 'chuspacalc no esta instalado en .venv'
        }
    } elseif (-not $venvListo) {
        Set-Resultado 'Paquete' 'ERROR' 'omitido porque no hay .venv'
    } else {
        # Los entornos creados con 'uv venv' no incluyen pip: se instala dentro de .venv.
        $pip = Invoke-Nativo -Exe $PythonVenv -Argumentos @('-m', 'pip', '--version')
        if ($pip.Codigo -ne 0) {
            Write-Host 'pip no esta en .venv; instalandolo con ensurepip (solo dentro de .venv) ...'
            $pip = Invoke-Nativo -Exe $PythonVenv -Argumentos @('-m', 'ensurepip', '--upgrade', '--default-pip')
            if ($pip.Codigo -ne 0) { Write-Host $pip.Texto }
        }
        if ($pip.Codigo -ne 0) {
            Set-Resultado 'Paquete' 'ERROR' 'pip no esta disponible en .venv y ensurepip fallo'
        } else {
            $r = Invoke-Nativo -Exe $PythonVenv -Argumentos @('-m', 'pip', 'install', '-e', '.[dev]')
            Write-Host $r.Texto
            if ($r.Codigo -ne 0) {
                Set-Resultado 'Paquete' 'ERROR' "pip install termino con codigo $($r.Codigo)"
            } else {
                Set-Resultado 'Paquete' 'OK' 'instalado en modo editable con extras [dev]'
            }
        }
    }

    # ---- 4. PySide6 --------------------------------------------------------
    Write-Paso '4. PySide6'
    if (-not $venvListo) {
        Set-Resultado 'PySide6' 'FALTA' 'no hay .venv donde comprobarlo'
        Write-Host 'Omitido: no hay .venv.' -ForegroundColor Yellow
    } else {
        $r = Invoke-Nativo -Exe $PythonVenv -Argumentos @(
            '-c', 'import PySide6; print(PySide6.__version__)')
        $ultima = $r.Lineas | Select-Object -Last 1
        if ($r.Codigo -eq 0 -and $ultima -match '^\d+\.\d+') {
            Set-Resultado 'PySide6' 'OK' "importa correctamente (version $ultima)"
            Write-Host "PySide6 $ultima importado correctamente."
        } else {
            Set-Resultado 'PySide6' 'ERROR' 'no se pudo importar'
            Write-Host $r.Texto
        }
    }

    # ---- 5. Herramientas descubiertas ------------------------------------
    Write-Paso '5. Herramientas descubiertas'
    if (-not $venvListo) {
        Set-Resultado 'Herramientas' 'FALTA' 'no hay .venv donde comprobarlo'
        Write-Host 'Omitido: no hay .venv.' -ForegroundColor Yellow
    } else {
        $codigo = 'from chuspacalc.core.registry import descubrir_herramientas; ' +
            'print(len(descubrir_herramientas()))'
        $r = Invoke-Nativo -Exe $PythonVenv -Argumentos @('-c', $codigo)
        $ultima = $r.Lineas | Select-Object -Last 1
        if ($r.Codigo -eq 0 -and $ultima -match '^\d+$') {
            Set-Resultado 'Herramientas' 'OK' "$ultima descubiertas"
            Write-Host "$ultima herramientas descubiertas."
        } else {
            Set-Resultado 'Herramientas' 'ERROR' 'no se pudo consultar el registry'
            Write-Host $r.Texto
        }
    }

    # ---- 6. python -m chuspacalc version -----------------------------------
    Write-Paso '6. python -m chuspacalc version'
    if (-not $venvListo) {
        Set-Resultado 'chuspacalc version' 'FALTA' 'no hay .venv donde ejecutarlo'
        Write-Host 'Omitido: no hay .venv.' -ForegroundColor Yellow
    } else {
        $r = Invoke-Nativo -Exe $PythonVenv -Argumentos @('-m', 'chuspacalc', 'version')
        Write-Host $r.Texto
        if ($r.Codigo -eq 0) {
            Set-Resultado 'chuspacalc version' 'OK' 'se ejecuto sin errores'
        } else {
            Set-Resultado 'chuspacalc version' 'ERROR' "termino con codigo $($r.Codigo)"
        }
    }

    # ---- Resumen -------------------------------------------------------
    Write-Host ''
    Write-Host '== Resumen' -ForegroundColor Cyan
    foreach ($clave in $Resumen.Keys) {
        $linea = "  {0,-20} {1}" -f $clave, $Resumen[$clave]
        $color = if ($Resumen[$clave].StartsWith('OK')) { 'Green' } else { 'Red' }
        Write-Host $linea -ForegroundColor $color
    }
    Write-Host ''
    if ($Fallos -eq 0) {
        Write-Host 'Entorno correcto.' -ForegroundColor Green
    } else {
        Write-Host "Se encontraron $Fallos problema(s). Revise el resumen." -ForegroundColor Red
    }
}
finally {
    Pop-Location
}

exit $(if ($Fallos -eq 0) { 0 } else { 1 })