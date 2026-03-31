def build_html(ddr_text):
    
    html = f"""
    <html>
    <head>
        <style>
            body {{ font-family: Arial; padding: 20px; }}
            h1 {{ text-align: center; }}
            h2 {{ color: #2d94a0; }}
        </style>
    </head>
    <body>
        <h1>Detailed Diagnostic Report (DDR)</h1>
        <pre>{ddr_text}</pre>
    </body>
    </html>
    """
    
    return html