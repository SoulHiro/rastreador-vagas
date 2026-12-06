from questionary import Style

# Cores com nomes ANSI ("ansimagenta"...): o próprio terminal escolhe o tom exato,
# então funcionam em tema claro e escuro. Com "#rrggbb" a cor seria fixa.
STYLE = Style(
    [
        ("qmark", "fg:ansimagenta bold"),  # o "?" antes da pergunta
        ("question", "bold"),  # o texto da pergunta
        ("answer", "fg:ansicyan bold"),  # a resposta, depois de enviada
        ("pointer", "fg:ansimagenta bold"),  # a seta dos menus
        ("highlighted", "fg:ansimagenta bold"),  # a opção sob a seta
        ("selected", "fg:ansicyan"),  # item marcado numa caixa de seleção
        ("separator", "fg:ansibrightblack"),  # linha divisória nas listas
        ("instruction", "fg:ansibrightblack"),  # a dica "(use as setas)"
        ("text", ""),  # texto comum
        ("disabled", "fg:ansibrightblack italic"),  # opção que não dá para escolher
    ]
)
