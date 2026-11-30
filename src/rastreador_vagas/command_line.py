def cli():
    company = input("Digite o nome da empresa: ").strip()
    if not company:
        print("Empresa não preenchida")
        return
    role = input("Digite o cargo: ").strip()
    if not role:
        print("Cargo não preenchido")
        return
    link = input("Digite o link: ").strip()
    salary = input("Digite o salario: ").strip()

    print(f"[enviada] {company} · {role} · {"R$" + salary if salary else "salário a combinar"}")
