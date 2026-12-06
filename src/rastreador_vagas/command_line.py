from questionary import Choice, select

from rastreador_vagas.helpers.clear_console import clear_CLI

VOLTAR = "voltar"


# ---------------------------------------------------------------------------
# Buscar vagas
# ---------------------------------------------------------------------------


def tela_buscar_vagas():
    while True:
        escolha = select(
            "Buscar vagas",
            choices=[
                Choice("Iniciar busca", value="start_search"),
                Choice("Voltar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return
        if escolha == "start_search":
            pass


# ---------------------------------------------------------------------------
# Revisar vagas novas
# ---------------------------------------------------------------------------


def tela_detalhe_vaga_nova():
    while True:
        escolha = select(
            "Detalhe da vaga",
            choices=[
                Choice("Abrir link", value="open_link"),
                Choice("Vou me candidatar", value="apply"),
                Choice("Descartar", value="discard"),
                Choice("Voltar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return
        if escolha == "open_link":
            pass
        elif escolha == "apply":
            pass
        elif escolha == "discard":
            pass


def tela_revisar_vagas():
    while True:
        escolha = select(
            "Revisar vagas novas",
            choices=[
                Choice("Ordenar por: nota / data", value="toggle_order"),
                Choice("Vaga de exemplo", value="job_detail"),
                Choice("Voltar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return
        if escolha == "toggle_order":
            pass
        elif escolha == "job_detail":
            clear_CLI()
            tela_detalhe_vaga_nova()


# ---------------------------------------------------------------------------
# Minhas candidaturas
# ---------------------------------------------------------------------------


def tela_detalhe_candidatura():
    while True:
        escolha = select(
            "Detalhe da candidatura",
            choices=[
                Choice("Mudar status", value="change_status"),
                Choice("Editar", value="edit"),
                Choice("Abrir link", value="open_link"),
                Choice("Remover", value="remove"),
                Choice("Voltar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return
        if escolha == "change_status":
            pass
        elif escolha == "edit":
            pass
        elif escolha == "open_link":
            pass
        elif escolha == "remove":
            pass


def tela_minhas_candidaturas():
    while True:
        escolha = select(
            "Minhas candidaturas",
            choices=[
                Choice("Filtrar por status", value="filter_status"),
                Choice("Vaga de exemplo", value="application_detail"),
                Choice("Voltar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return
        if escolha == "filter_status":
            pass
        elif escolha == "application_detail":
            clear_CLI()
            tela_detalhe_candidatura()


# ---------------------------------------------------------------------------
# Adicionar vaga manualmente
# ---------------------------------------------------------------------------


def tela_adicionar_vaga():
    while True:
        escolha = select(
            "Adicionar vaga manualmente",
            choices=[
                Choice("Salvar", value="save"),
                Choice("Cancelar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return
        if escolha == "save":
            pass


# ---------------------------------------------------------------------------
# Meu perfil
# ---------------------------------------------------------------------------


def tela_meu_perfil():
    while True:
        escolha = select(
            "Meu perfil",
            choices=[
                Choice("Cargos desejados", value="desired_roles"),
                Choice("Faixa salarial", value="expected_salary"),
                Choice("Modalidades", value="work_modes"),
                Choice("Idiomas", value="languages"),
                Choice("Tecnologias", value="skills"),
                Choice("Links", value="links"),
                Choice("Refazer o questionário", value="redo_onboarding"),
                Choice("Voltar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return
        pass


# ---------------------------------------------------------------------------
# Configurações
# ---------------------------------------------------------------------------


def tela_configuracoes():
    while True:
        escolha = select(
            "Configurações",
            choices=[
                Choice("Tema", value="theme"),
                Choice("Provedor de IA", value="ai_provider"),
                Choice("Fontes", value="sources"),
                Choice("Limite de análises", value="analysis_limit"),
                Choice("Voltar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return
        pass


# ---------------------------------------------------------------------------
# Ajuda e sobre
# ---------------------------------------------------------------------------


def tela_ajuda_e_sobre():
    while True:
        escolha = select(
            "Ajuda e sobre",
            choices=[
                Choice("Voltar", value=VOLTAR),
            ],
        ).ask()
        if escolha is None or escolha == VOLTAR:
            clear_CLI()
            return


# ---------------------------------------------------------------------------
# Menu principal
# ---------------------------------------------------------------------------

TELAS = {
    "job_search": tela_buscar_vagas,
    "review_jobs": tela_revisar_vagas,
    "my_applications": tela_minhas_candidaturas,
    "add_application_manual": tela_adicionar_vaga,
    "my_profile": tela_meu_perfil,
    "settings": tela_configuracoes,
    "help_and_about": tela_ajuda_e_sobre,
}


def menu_principal():
    while True:
        escolha = select(
            "Menu",
            choices=[
                Choice("Buscar vagas", value="job_search"),
                Choice("Revisar vagas novas (x)", value="review_jobs"),
                Choice("Minhas candidaturas", value="my_applications"),
                Choice("Adicionar vaga manualmente", value="add_application_manual"),
                Choice("Meu perfil", value="my_profile"),
                Choice("Configurações", value="settings"),
                Choice("Ajuda e sobre", value="help_and_about"),
                Choice("Sair", value="sair"),
            ],
        ).ask()
        if escolha is None or escolha == "sair":
            clear_CLI()
            return
        clear_CLI()
        TELAS[escolha]()
