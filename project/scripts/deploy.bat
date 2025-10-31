@echo off
:: CodeInsight Windows Deployment Script
:: Deploys CodeInsight in various modes on Windows

setlocal enabledelayedexpansion

:: Default values
set DEPLOYMENT_MODE=local
set ENVIRONMENT=production
set OLLAMA_MODEL=llama3.2
set BACKUP_DATA=true
set VERIFY_INSTALLATION=true

:: Colors for output (Windows)
set GREEN=[92m
set YELLOW=[93m
set RED=[91m
set BLUE=[94m
set NC=[0m

:parse_args
if "%1"=="" goto start_deployment
if "%1"=="-m" set DEPLOYMENT_MODE=%2& shift& shift& goto parse_args
if "%1"=="--mode" set DEPLOYMENT_MODE=%2& shift& shift& goto parse_args
if "%1"=="-e" set ENVIRONMENT=%2& shift& shift& goto parse_args
if "%1"=="--env" set ENVIRONMENT=%2& shift& shift& goto parse_args
if "%1"=="-M" set OLLAMA_MODEL=%2& shift& shift& goto parse_args
if "%1"=="--model" set OLLAMA_MODEL=%2& shift& shift& goto parse_args
if "%1"=="--no-backup" set BACKUP_DATA=false& shift& goto parse_args
if "%1"=="--no-verify" set VERIFY_INSTALLATION=false& shift& goto parse_args
if "%1"=="-h" goto show_usage
if "%1"=="--help" goto show_usage
echo Unknown option: %1
goto show_usage

:show_usage
echo %BLUE%CodeInsight Windows Deployment Script%NC%
echo.
echo Usage: %0 [OPTIONS]
echo.
echo Options:
echo   -m, --mode MODE         Deployment mode: local, docker (default: local)
echo   -e, --env ENV          Environment: dev, staging, production (default: production)
echo   -M, --model MODEL      Ollama model to install (default: llama3.2)
echo   --no-backup           Skip data backup
echo   --no-verify           Skip installation verification
echo   -h, --help            Show this help message
echo.
echo Examples:
echo   %0 --mode docker --env production
echo   %0 --mode local --model llama2
goto :eof

:log
echo %GREEN%[%date% %time%] %~1%NC%
goto :eof

:warn
echo %YELLOW%[%date% %time%] WARNING: %~1%NC%
goto :eof

:error
echo %RED%[%date% %time%] ERROR: %~1%NC%
exit /b 1

:start_deployment
call :log "Starting CodeInsight deployment..."
call :log "Mode: %DEPLOYMENT_MODE%"
call :log "Environment: %ENVIRONMENT%"
call :log "Ollama Model: %OLLAMA_MODEL%"

call :check_dependencies
if errorlevel 1 goto :eof

call :backup_existing_data
if errorlevel 1 goto :eof

if "%DEPLOYMENT_MODE%"=="local" call :deploy_local
if "%DEPLOYMENT_MODE%"=="docker" call :deploy_docker
if errorlevel 1 goto :eof

call :verify_deployment
if errorlevel 1 goto :eof

call :log "Deployment completed successfully!"
call :log "Next steps:"
call :log "  1. Update documentation: python cli.py update react"
call :log "  2. Query documentation: python cli.py query 'How to create components?'"
call :log "  3. Monitor performance: python cli.py perf stats"
goto :eof

:check_dependencies
call :log "Checking deployment dependencies..."

if "%DEPLOYMENT_MODE%"=="local" (
    python --version >nul 2>&1
    if errorlevel 1 (
        call :error "Python is required"
        exit /b 1
    )
    
    pip --version >nul 2>&1
    if errorlevel 1 (
        call :error "pip is required"
        exit /b 1
    )
)

if "%DEPLOYMENT_MODE%"=="docker" (
    docker --version >nul 2>&1
    if errorlevel 1 (
        call :error "Docker is required"
        exit /b 1
    )
    
    docker-compose --version >nul 2>&1
    if errorlevel 1 (
        call :error "Docker Compose is required"
        exit /b 1
    )
)

call :log "Dependencies check passed"
goto :eof

:backup_existing_data
if "%BACKUP_DATA%"=="true" (
    if exist "data" (
        call :log "Creating backup of existing data..."
        
        for /f "tokens=2 delims==" %%a in ('wmic OS Get localdatetime /value') do set "dt=%%a"
        set "YY=%dt:~2,2%" & set "YYYY=%dt:~0,4%" & set "MM=%dt:~4,2%" & set "DD=%dt:~6,2%"
        set "HH=%dt:~8,2%" & set "Min=%dt:~10,2%" & set "Sec=%dt:~12,2%"
        set "backup_dir=backup-%YYYY%%MM%%DD%-%HH%%Min%%Sec%"
        
        mkdir "%backup_dir%" 2>nul
        
        if exist "data" xcopy /E /I "data" "%backup_dir%\data" >nul
        if exist "logs" xcopy /E /I "logs" "%backup_dir%\logs" >nul
        if exist "configs" xcopy /E /I "configs" "%backup_dir%\configs" >nul
        
        call :log "Backup created at: %backup_dir%"
    )
)
goto :eof

:deploy_local
call :log "Starting local deployment..."

call :log "Installing Python dependencies..."
pip install -r requirements.txt
if errorlevel 1 (
    call :error "Failed to install dependencies"
    exit /b 1
)

call :log "Running installation script..."
python install.py
if errorlevel 1 (
    call :error "Installation script failed"
    exit /b 1
)

:: Check Ollama
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    call :warn "Ollama not detected. Please install from https://ollama.ai/"
) else (
    call :log "Installing Ollama model: %OLLAMA_MODEL%"
    ollama pull "%OLLAMA_MODEL%" || call :warn "Failed to pull model %OLLAMA_MODEL%"
)

call :log "Local deployment completed"
goto :eof

:deploy_docker
call :log "Starting Docker deployment..."

call :log "Building Docker image..."
docker-compose build
if errorlevel 1 (
    call :error "Docker build failed"
    exit /b 1
)

call :log "Starting services..."
docker-compose up -d
if errorlevel 1 (
    call :error "Failed to start Docker services"
    exit /b 1
)

call :log "Waiting for Ollama to be ready..."
set /a count=0
:wait_ollama
set /a count+=1
if %count% GTR 30 (
    call :warn "Ollama timeout - continuing anyway"
    goto ollama_ready
)

curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    timeout /t 2 /nobreak >nul
    goto wait_ollama
)

:ollama_ready
call :log "Installing Ollama model: %OLLAMA_MODEL%"
docker-compose exec ollama ollama pull "%OLLAMA_MODEL%" || call :warn "Failed to pull model %OLLAMA_MODEL%"

call :log "Docker deployment completed"
call :log "Services available at:"
call :log "  - CodeInsight: http://localhost:8080"
call :log "  - Ollama: http://localhost:11434"
goto :eof

:verify_deployment
if "%VERIFY_INSTALLATION%"=="true" (
    call :log "Verifying deployment..."
    
    if "%DEPLOYMENT_MODE%"=="local" (
        python cli.py --help >nul 2>&1
        if errorlevel 1 (
            call :error "CLI not working"
            exit /b 1
        )
        
        python cli.py perf system-metrics >nul 2>&1
        if errorlevel 1 (
            call :error "Performance monitoring not working"
            exit /b 1
        )
    )
    
    if "%DEPLOYMENT_MODE%"=="docker" (
        docker-compose exec codeinsight python cli.py --help >nul 2>&1
        if errorlevel 1 (
            call :error "Docker CLI not working"
            exit /b 1
        )
    )
    
    call :log "Deployment verification passed"
)
goto :eof