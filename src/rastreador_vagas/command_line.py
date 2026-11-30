def cli():
    company = input("Digite o nome da empresa: ")
    role = input("Digite o cargo: ")
    link = input("Digite o link: ")
    salary = input("Digite o salario: ")

    print(f"[enviada] {company} · {role} · {"R$" + salary if salary else "salário a combinar"}")
