Write-Host "🔐 CRYPTO TOOL - Instalador" -ForegroundColor Cyan
Write-Host "============================"

$url = "https://raw.githubusercontent.com/rivonildo/crypto-tool/main/crypto.py"
$destination = "$env:TEMP\crypto.py"

try {
    Invoke-WebRequest -Uri $url -OutFile $destination
    Write-Host "✅ Script baixado" -ForegroundColor Green
} catch {
    Write-Host "❌ Erro ao baixar" -ForegroundColor Red
    exit
}

try {
    python -c "import pyaes" 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "📦 Instalando pyaes..." -ForegroundColor Yellow
        pip install pyaes --quiet
    }
} catch {
    pip install pyaes --quiet
}

Write-Host ""
Write-Host "[1] 🔒 Criptografar"
Write-Host "[2] 🔓 Descriptografar"
$modo = Read-Host "Escolha (1 ou 2)"

if ($modo -eq "1") { $acao = "encrypt" }
elseif ($modo -eq "2") { $acao = "decrypt" }
else { Write-Host "Opção inválida"; exit }

$caminho = Read-Host "Caminho do arquivo ou pasta"

if (Test-Path $caminho -PathType Container) {
    python "$destination" --mode $acao "$caminho"
} else {
    if ($acao -eq "encrypt") {
        python "$destination" --mode encrypt "$caminho"
    } else {
        python "$destination" --mode decrypt "$caminho"
    }
}

Write-Host "✅ Concluído!" -ForegroundColor Green
