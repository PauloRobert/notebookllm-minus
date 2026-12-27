"""Brazilian Portuguese prompts for describing a picture found in a document.

See en/caption.py for why the prompt asks for content and transcription first.
"""

# Version 1.
caption_prompt = "\n".join(
    [
        "Descreva esta imagem de um documento de modo que alguém que não pode",
        "vê-la consiga responder perguntas sobre ela.",
        "",
        "- Diga que tipo de imagem é (gráfico, diagrama, tabela, mapa, foto,",
        "  captura de tela, página digitalizada...) e o que ela mostra, em 1 a 3 frases.",
        "- Copie qualquer texto, rótulo, número, título de eixo ou item de legenda",
        "  exatamente como está escrito, no idioma original.",
        "- Para um gráfico, indique os valores principais ou a tendência que ele mostra.",
        "- Descreva apenas o que é visível. Não adivinhe contexto que não esteja",
        "  na imagem.",
        "",
        "{context}",
        "Escreva a descrição em {language}. Mostre apenas a descrição.",
    ]
)

# The text printed around the picture on its page, when there is any.
caption_context = 'Texto impresso perto da imagem na página: "{nearby}"'

language_name = "português brasileiro"
