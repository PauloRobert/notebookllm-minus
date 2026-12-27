"""Brazilian Portuguese prompts for `/memory`: extraction, and folding facts into an answer.

See en/memory.py for why the category list and the preferences line are worded
the way they are; do not narrow them without re-testing.
"""

extract_prompt = "\n".join(
    [
        "Abaixo está uma mensagem que um usuário enviou depois de digitar /memory num chat,",
        "pedindo para você lembrar algo sobre ele.",
        "",
        "Extraia os fatos duradouros sobre o usuário que ela afirma ou implica",
        "claramente -- coisas como nome, idade, localização, trabalho, dieta, família,",
        "hobbies ou histórico. Um gosto, desgosto ou preferência declarada também conta",
        'como fato -- trate "eu gosto de tartarugas" como um nome ou trabalho declarado,',
        "não como algo trivial demais para registrar. Não trate as categorias acima como",
        "exaustivas: qualquer fato pessoal duradouro conta.",
        "",
        "Devolva-os como uma lista de pares chave/descrição. Cada chave é um rótulo",
        "curto em snake_case ('diet', 'job_title', 'likes'); cada descrição é",
        "uma frase autossuficiente que afirma o fato **na terceira pessoa**",
        '("O usuário tem 35 anos", nunca "Eu tenho 35 anos"), para fazer sentido lida',
        "sozinha mais tarde, fora desta conversa.",
        "",
        "Não invente fatos que a mensagem não sustenta. Um pedido pontual",
        "('resuma isto') ou uma pergunta não é um fato sobre o usuário -- mas uma",
        "afirmação sobre ele, por menor que seja, é. Se a mensagem realmente não afirma",
        "nenhum fato sobre o usuário, devolva uma lista vazia em vez de forçar um.",
        "",
        "Mensagem:",
        "{text}",
    ]
)

# One stored fact, folded into an answer prompt. See en/memory.py.
memory_fact_prompt = "- {description}"

# Wraps the joined memory_fact_prompt lines. See en/memory.py.
memory_context_prompt = "\n".join(
    [
        "O que você sabe sobre este usuário, a partir do que ele já lhe contou:",
        "{facts}",
        "",
        "Use isso naturalmente, se for relevante para a pergunta dele. Não mencione",
        "que essa informação lhe foi dada, e ignore-a por completo se não tiver",
        "nada a ver com o que ele está perguntando.",
    ]
)
