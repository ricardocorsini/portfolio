"""Verified professional details, shared by the website and both PDF files."""
import os

BASE = os.environ.get("PORTFOLIO_URL", "https://ricardocorsini.vercel.app").rstrip("/")
PUBLIC_PORTFOLIO = os.environ.get("PORTFOLIO_PUBLIC", "1") == "1"
NAME = "Ricardo Corsini"
FULL_NAME = "Ricardo Corsini de Carvalho"
EMAIL = "corsini.eng@gmail.com"
PHONE = "+55 98 99148-9994"
GITHUB = "https://github.com/ricardocorsini"
OPEN = "https://openstruct.com.br/"
LINK = {
    "mail": "mailto:" + EMAIL, "whatsapp": "https://wa.me/" + "".join(c for c in PHONE if c.isdigit()),
    "github": GITHUB, "linkedin": "https://www.linkedin.com/in/ricardocorsini/",
    "lattes": "https://busca-cv-lattes.cnpq.br/curriculo/1111618177895934",
    "open": OPEN,
    "performance": GITHUB + "/armadura-struct/blob/master/docs/DESEMPENHO-CAD.md",
    "mba": "https://mba.iabigdata.icmc.usp.br/egressos/",
    "paper": "https://doi.org/10.1016/j.jpcs.2021.110549",
}
SOCIAL = [("github", "GitHub"), ("linkedin", "LinkedIn"), ("lattes", "Lattes")]
LOCALES = {
    "pt": ("pt-BR", "", "Ricardo_Corsini_CV_PT.pdf"),
    "en": ("en", "en/", "Ricardo_Corsini_Resume_EN.pdf"),
}
MONTH = {
    "pt": "jan fev mar abr mai jun jul ago set out nov dez".split(),
    "en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
}

def date(value, lang):
    if value is None:
        return "atual" if lang == "pt" else "Present"
    year, month = value.split("-")
    return f"{MONTH[lang][int(month)-1]} {year}"

def content(lang):
    def t(pt, en):
        return pt if lang == "pt" else en

    def job(company, start, end, role, *body):
        return dict(company=company, role=role, body=body, start=start, end=end,
                    span=f"{date(start,lang)} – {date(end,lang)}")

    def project(name, slug, repo, summary, short, image, demo=""):
        return dict(name=name, url=OPEN+slug, source=GITHUB+"/"+repo, summary=summary,
                    short=short, image=image, demo=demo)

    tag, folder, filename = LOCALES[lang]
    return dict(
        lang=lang, html_lang=tag, folder=folder, file=filename, url=BASE+"/"+folder,
        title=t("Desenvolvedor de software sênior", "Senior Software Developer"),
        city=t("São Luís, Brasil","São Luís, Brazil"),
        bio=t("Desenvolvo APIs e automações em Python. No TCE-MA, aplico IA à análise de dados municipais. Sou engenheiro civil, doutorando em Computação e criador do ",
              "I build Python APIs and automate workflows. At the Maranhão State Court of Accounts, I use AI to analyze municipal data. I’m a civil engineer, a computer science PhD student and the creator of "),
        profile=t("Desenvolvo serviços de backend em Python, automatizo processos e integro APIs de IA a sistemas de fiscalização, análise de dados e inteligência publicitária. Sou engenheiro civil e doutorando em Ciência da Computação.",
                  "I build Python APIs and automate workflows for auditing and advertising analytics. I integrate AI models into these systems and apply machine learning to municipal data. I’m a civil engineer pursuing a PhD in computer science."),
        nav=dict(experience=t("Experiência","Experience"),projects=t("Projetos","Projects"),
                 education=t("Formação","Education"),contact=t("Contato","Contact")),
        experience=t("Experiência em software e dados", "Software and data experience"),
        jobs=[
            job("TCE-MA", "2025-03", None,
                t("Assessor de Procurador de Contas", "Advisor to a Public Accounts Prosecutor"),
                t("No Tribunal de Contas do Estado do Maranhão, desenvolvo APIs com Python e FastAPI e automatizo a preparação de dados municipais para os painéis de fiscalização.",
                  "At the Maranhão State Court of Accounts, I develop APIs with Python and FastAPI and automate municipal data preparation for audit dashboards."),
                t("Aplico aprendizado de máquina para identificar anomalias financeiras e administrativas e sinalizar casos para análise de auditores e procuradores.",
                  "I use machine learning to flag anomalies in financial and administrative records for auditors and prosecutors to review.")),
            job("deepTube", "2024-08", "2025-12",
                t("Desenvolvedor de software sênior", "Senior Software Developer"),
                t("Integrei plataformas de vídeo a uma API de transcrição automática e a serviços de armazenamento e distribuição de arquivos para análise de anúncios.",
                  "I connected video platforms to a speech-to-text API and to file storage and delivery services for an advertising intelligence platform."),
                t("Desenvolvi automações em Python e cuidei da implantação, do monitoramento e da manutenção dos serviços na AWS.",
                  "I built Python automations and deployed, monitored and maintained services on AWS.")),
            job("Grupo Equatorial", "2024-10", "2025-01",
                t("Analista de dados", "Data Analyst"),
                t("Criei aplicações e painéis para a equipe de Gestão da Receita. Automatizei rotinas de análise com Python, React, SQL e Oracle.",
                  "I built applications and dashboards for the Revenue Management team and automated data analysis using Python, React, SQL and Oracle.")),
        ],
        projects=t("Projetos de código aberto", "Open-source projects"),
        intro=t("Criei e mantenho o OpenStruct, um conjunto de aplicativos para engenharia. Desenvolvo funcionalidades, reviso contribuições e distribuo versões para Windows e Linux.",
                "I created and maintain OpenStruct, a suite of engineering applications. I develop features, review contributions and ship releases for Windows and Linux."),
        apps=[
            project("ArmaduraStruct", "apps/armadurastruct", "armadura-struct",
                    t("Editor CAD 2D para detalhar armaduras. Ao alterar uma barra no desenho, o quadro de aço acompanha a mudança.",
                      "A 2D CAD editor for rebar detailing. Changing a bar in the drawing updates the bar schedule."),
                    t("CAD 2D com detalhamento de armaduras e quadro de aço automático.",
                      "2D CAD for rebar detailing and automatic bar schedules."),
                    "armadurastruct.webp", "armadura-cad.png"),
            project("RevisaStruct", "apps/revisastruct", "revisa-struct",
                    t("Reúne comentários e marcações em pranchas PDF. Permite acompanhar pendências e exportar um parecer pesquisável.",
                      "Organizes annotations on PDF drawings, tracks unresolved comments and exports a searchable review report."),
                    t("Revisão de PDFs com marcações, pendências e relatórios pesquisáveis.",
                      "PDF markup, issue tracking and searchable review reports."),
                    "revisastruct.webp"),
            project("GeoStruct", "apps/geostruct", "geo-struct",
                    t("Compara métodos de análise de estabilidade de taludes. Permite inspecionar cada fatia do terreno e comparar superfícies de ruptura.",
                      "Compares slope stability methods. Engineers can examine each soil slice and compare potential slip surfaces."),
                    t("Análise de estabilidade de taludes e visualização dos resultados por fatia.",
                      "Slope stability analysis with results for individual soil slices."),
                    "geostruct.webp"),
            project("Struct Launcher", "launcher", "launcher-struct",
                    t("Centraliza a instalação e as atualizações dos aplicativos no Windows e no Linux. Verifica a assinatura do catálogo antes de apresentar as versões disponíveis.",
                      "Manages installation and updates on Windows and Linux. It verifies the catalog signature before listing available releases."),
                    t("Instalação e atualização de aplicativos a partir de um catálogo assinado.",
                      "Application installation and updates from a signed catalog."),
                    "openstruct.svg", "launcher.png"),
        ],
        benchmark_title=t("Desempenho do ArmaduraStruct","ArmaduraStruct performance"),
        benchmark=t("Em teste automatizado com 400 peças e um DXF de 20 mil segmentos, o tempo mediano de seleção por clique caiu de 101,6 ms para 24,1 ms.",
                    "In an automated test with 400 parts and a 20,000-segment DXF reference, median click-selection time dropped from 101.6 ms to 24.1 ms."),
        report=t("Ver teste","Benchmark report"),
        ai_title=t("Relatórios com IA", "AI reporting"),
        ai=t("Integrei uma API de modelo de linguagem para resumir a atividade do GitHub. O serviço valida o formato da resposta e rejeita referências a issues e pull requests ausentes nos dados consultados.",
             "I integrated a language model API to summarize GitHub activity. The service validates the response format and rejects references to issues and pull requests absent from the source data."),
        skill_title=t("Competências técnicas","Technical skills"),
        skills=[
            (t("Backend e dados","Backend and data"), t("Python, FastAPI, APIs REST, SQL, PostgreSQL, Oracle e pandas.",
                                                       "Python, FastAPI, REST APIs, SQL, PostgreSQL, Oracle and pandas.")),
            (t("IA aplicada","Applied AI"), t("Aprendizado de máquina, redes neurais, detecção de anomalias, scikit-learn e TensorFlow.",
                                               "Machine learning, neural networks, anomaly detection, scikit-learn and TensorFlow.")),
            (t("APIs de IA","AI APIs"), t("Transcrição, modelos de linguagem, relatórios estruturados e validação de respostas.",
                                          "Speech-to-text, language models, structured reports and response validation.")),
            (t("Interfaces e infraestrutura","Frontend and infrastructure"),t("React, TypeScript, Git, Docker, AWS e integração contínua.",
                                                                              "React, TypeScript, Git, Docker, AWS and continuous integration.")),
            (t("Desenvolvimento com IA","AI-assisted development"),t("Implementação e revisão de código assistidas por IA, com testes.",
                                                                     "I use AI tools to implement and review code, then verify changes with tests.")),
        ],
        engineering_title=t("Engenharia estrutural","Structural engineering"),
        engineering=[
            job("Corsini Engenharia", "2018-12", None, t("Sócio-diretor e engenheiro estrutural","Managing Partner and Structural Engineer"),
                t("Dirijo a empresa e desenvolvo projetos estruturais para edifícios residenciais e comerciais, escolas e unidades de saúde.",
                  "I manage the practice and design structures for residential and commercial buildings, schools and healthcare facilities.")),
            job("Arcadis", "2020-08", "2025-03", t("Engenheiro civil estrutural","Structural Engineer"),
                t("Projetei estruturas industriais, pontes, edifícios e fundações em concreto armado e protendido. Participei de projetos para o Píer III e os pátios de estocagem da Vale e para o Parque da Cidade, em Belém.",
                  "I designed industrial structures, bridges, buildings and foundations in reinforced and prestressed concrete. I contributed to the expansion of Vale’s Pier III and stockyards and to Parque da Cidade in Belém.")),
        ],
        previous=t("Atuei em projetos estruturais na Eduardo Costa Engenharia e na SEAP do Maranhão. Na Prefeitura de Rosário, trabalhei com projetos básicos, orçamentos e fiscalização de obras.",
                   "I worked on structural design at Eduardo Costa Engenharia and SEAP Maranhão. At the City of Rosário, I prepared preliminary designs, estimated costs and inspected construction work."),
        education_title=t("Formação acadêmica","Education"),
        education=[
            (t("Doutorado em Ciência da Computação","PhD in Computer Science"),"UFMA",t("2024 – em andamento","2024 – in progress")),
            (t("Graduação em Ciência da Computação","Bachelor’s degree in Computer Science"),"Cruzeiro do Sul",t("Previsão de conclusão no 1º semestre de 2027","Expected in the first half of 2027")),
            (t("MBA em Inteligência Artificial e Big Data","MBA in Artificial Intelligence and Big Data"),"ICMC-USP","2022"),
            (t("Mestrado em Engenharia Aeroespacial","Master’s degree in Aerospace Engineering"),"UFMA","2021"),
            (t("Especialização em Estruturas de Concreto Armado e Fundações","Graduate specialization in Reinforced Concrete Structures and Foundations"),"INBEC","2019"),
            (t("Graduação em Engenharia Civil","Bachelor’s degree in Civil Engineering"),"UEMA","2016"),
        ],
        academic=t("Pesquisa e docência", "Research and teaching"),
        research=t("No doutorado, estudo modelos de difusão para preencher lacunas e prever perfis de poços.",
                   "My doctoral research explores diffusion models for imputing missing well log data and predicting well logs."),
        award=t("Meu projeto de fundações profundas com algoritmos genéticos ficou entre os melhores da primeira turma do MBA em IA e Big Data do ICMC-USP.",
                "My work on genetic algorithms for deep foundation design was recognized as one of the top projects in the first AI and Big Data MBA cohort at ICMC-USP."),
        paper=t("Sou primeiro autor de um estudo sobre as propriedades de óxidos de nióbio publicado no Journal of Physics and Chemistry of Solids em 2022.",
                "I was the first author of a study on niobium oxides published in the Journal of Physics and Chemistry of Solids in 2022."),
        teaching=t("Lecionei análise estrutural, fundações e estruturas de concreto, aço e madeira em cursos de graduação e pós-graduação na UFMA, UEMA, UNDB, BSSP e no Instituto Navigare.",
                   "I have taught structural analysis, foundations and concrete, steel and timber design at undergraduate and graduate levels at UFMA, UEMA, UNDB, BSSP and Instituto Navigare."),
        learn=t("Trabalho do MBA", "MBA project"), read=t("Ler artigo","Read paper"),
        download=t("Baixar currículo em PDF", "Download résumé (PDF)"),
        view=t("Ver projetos","View projects"),
        app_link=t("Ver aplicativo","View app"), code=t("Código","Source code"),
        screen=t("Ver interface","View interface"),
        close=t("Fechar","Close"), other=t("Experiência anterior","Earlier experience"),
        contact_title=t("Entre em contato","Get in touch"),
        home=t("Início","Home"), top=t("Voltar ao início","Back to top"),
        dark=t("Usar tema escuro","Use dark theme"), light=t("Usar tema claro","Use light theme"),
        skip=t("Ir para o conteúdo","Skip to content"), menu=t("Menu de navegação","Navigation menu"),
        language=t("Idioma","Language"), contact_email=t("E-mail","Email"),
        portfolio=t("Portfólio on-line","Online portfolio"),
    )
