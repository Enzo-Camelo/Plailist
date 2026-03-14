from fastapi import FastAPI
from fastapi.responses import HTMLResponse

# .\.venv\Scripts\activate
# fazer scrapping de letras de música no site https://www.letras.mus.br/ na div lyric-original
# usar a gemini api para analisar a letra da música e retornar se ela é aceitável para um cristão ouvir
# criar um banco de dados para armazenar as letras das músicas e as análises

app = FastAPI(title="Plailist")

@app.get("/")
async def root():
    return {"status": "running"}

@app.get("/status", response_class=HTMLResponse)
async def status():
    return """
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Plailist Status</title>
        <style>
            :root {
                --primary: #6366f1;
                --bg: #0f172a;
                --text: #f8fafc;
            }
            body {
                font-family: 'Inter', system-ui, -apple-system, sans-serif;
                background-color: var(--bg);
                color: var(--text);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            .card {
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                padding: 2rem;
                border-radius: 1rem;
                text-align: center;
                box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
            }
            .status-dot {
                display: inline-block;
                width: 12px;
                height: 12px;
                background-color: #22c55e;
                border-radius: 50%;
                margin-right: 8px;
                box-shadow: 0 0 15px #22c55e;
                animation: pulse 2s infinite;
            }
            @keyframes pulse {
                0% { opacity: 1; }
                50% { opacity: 0.5; }
                100% { opacity: 1; }
            }
            h1 { font-weight: 700; margin-bottom: 0.5rem; }
            p { color: #94a3b8; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1><span class="status-dot"></span>Plailist API</h1>
            <p>Servidor rodando corretamente!</p>
        </div>
    </body>
    </html>
    """