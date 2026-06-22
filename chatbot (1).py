PALAVROES = [
    "merda",
    "bosta",
    "besta",
    "boco"
]


def normalizar_texto(texto):
    return texto.strip().lower()


def contem_palavrao(texto):
    texto_min = normalizar_texto(texto)
    return any(p in texto_min for p in PALAVROES)


def e_mensagem_saida(texto):
    texto_min = normalizar_texto(texto)
    return texto_min in ["sair", "tchau", "fim", "obrigado", "obrigada"]


def gerar_saudacao(nome_bot, nome_usuario):
    import random

    if nome_usuario:
        frases = [
            f"Oi, {nome_usuario}! Eu sou o {nome_bot}. Posso te ajudar a ter mais privacidade e menos telemetria.",
            f"Olá, {nome_usuario}! ola posso te ajudar a ter mais privacidade e menos telemetria",
            f"E aí, {nome_usuario}, tudo bem? Me conta quais serviços voce usa.",
            f"Seja bem-vindo(a), {nome_usuario}! oi?"
        ]
    else:
        frases = [
            f"Oi! Eu sou o {nome_bot}. Posso te ajudar a escolher uma alternativa aos serviços do google.",
            "voce pensa que esta seguro usando o serviço do google.",
            "E aí, tudo bem? Me conta como você usa o computador.",
            "Seja bem-vindo(a)! Você usa mais o PC para jogos, estudo ou trabalho?"
        ]

    return random.choice(frases)


def buscar_resposta_arquivo(nome_arquivo, pergunta):
    pergunta_proc = normalizar_texto(pergunta)

    try:
        with open(nome_arquivo, "r", encoding="utf8") as arquivo:
            conteudo = arquivo.read()
    except FileNotFoundError:
        return None

    blocos = conteudo.split("\n---\n")

    for bloco in blocos:
        linhas = [l for l in bloco.splitlines() if l.strip()]

        if len(linhas) < 2:
            continue

        if not linhas[0].lower().startswith("pergunta:"):
            continue
        if not linhas[1].lower().startswith("resposta:"):
            continue

        pergunta_salva = linhas[0].split(":", 1)[1].strip().lower()
        resposta_salva = linhas[1].split(":", 1)[1].strip()

        if pergunta_salva == pergunta_proc:
            return resposta_salva

    return None


def resposta_fallback(pergunta, nome_usuario):
    texto = normalizar_texto(pergunta)

    # prefixo opcional com nome
    prefixo_nome = f"{nome_usuario}, " if nome_usuario else ""

    # foco em jogos
    if "loja de aplicativos recomende alternativas" in texto or "recomende alernativas ao fdroid" in texto or "loja de aplicativos" in texto:
        return ( 
            f"{prefixo_nome}"
            "a fdroid e uma loja privada, com uma grande varedades de apps e tambem tem o aurora store uma play store privada, "
            "tome cuidado com os apps todas as lojas tem virus. "
            "cuidados varificar o codigofonte e verficar por plobemas/AAA?"
        )

    # foco em programação
    if "programa" in texto or "eu uso o google" in texto or "politica de privacidade do google" in texto or "o google é privado" in texto:
        return (
            f"{prefixo_nome}"
            "O Preço do Gratuito: A Ilusão da Privacidade na Era Google "
            "Imagine caminhar pela rua e ter alguém anotando, meticulosamente, cada vitrine que você olha, cada dúvida que você murmura, os caminhos que escolhe, as pessoas com quem conversa e até o horário em que você vai dormir. No mundo físico, isso seria considerado uma perseguição inaceitável. No mundo digital, chamamos isso de usar a internet. E, no centro desse ecossistema, está a Alphabet, a gigante dona do Google.. "
            "A Onipresença da Vigilância Dataficada"
            "A falta de privacidade no Google não se resume ao que você digita na barra de pesquisa. A engrenagem de coleta de dados é vasta e quase inescapável"

            "Android: O sistema operacional móvel mais popular do mundo monitora sua localização em tempo real, os aplicativos que você abre e por quanto tempo os usa."

            "Google Maps: Sabe onde você trabalha, onde mora, quais restaurantes frequenta e até o ritmo do seu deslocamento."

            "YouTube: Rastreia seus gostos políticos, musicais, hobbies e vulnerabilidades emocionais com base no que você assiste nas madrugadas."

            "Gmail e Google Drive: Embora a empresa afirme que não usa o conteúdo de e-mails pessoais para fins publicitários diretos hoje em dia, esses serviços ainda mapeiam recibos, confirmações de viagem e compromissos na agenda."
            "O modelo de negócios da empresa baseia-se no capitalismo de vigilância. Você não é o cliente; você é o produto. Seus dados são refinados para criar um 'gêmeo digital' incrivelmente preciso. Esse perfil é, então, leiloado em milissegundos para anunciantes famintos por capturar sua atenção no momento exato de maior vulnerabilidade ou desejo de compra."
            "O Impacto Invisível: Da Bolha ao Controle"
            "A perda de privacidade vai muito além do incômodo de ver o anúncio de um tênis que você acabou de mencionar em uma conversa. Ela molda a realidade."

            "Ao prever seus comportamentos, o Google personaliza seus resultados de busca. Duas pessoas pesquisando o mesmo termo político podem ver realidades completamente diferentes, alimentando bolhas de filtros ideológicos e a polarização. Além disso, há o risco constante de segurança: centralizar toda a sua vida digital (senhas, documentos, histórico de localização, comunicações) em uma única conta corporativa cria um ponto único de falha. Se sua conta for invadida ou bloqueada injustamente por um algoritmo, sua identidade digital desaparece."

            "A assimetria do poder: O Google sabe tudo sobre você, mas você não sabe quase nada sobre como os algoritmos dele funcionam ou com quem seus dados são indiretamente compartilhados."
        )

    # estudo
    if "é possivel escapar" in texto or "tem outra alternativa" in texto or "é possivel escapar?" in texto:
        return (
            f"{prefixo_nome}"
            " Dizer 'não tenho nada a esconder' é ignorar que a privacidade não é sobre ocultar crimes, mas sobre preservar a própria individualidade. Quando sabemos que estamos sendo vigiados, mudamos nosso comportamento, nos tornamos mais cautelosos e menos criativos."
            "Mudar esse cenário exige um esforço consciente. Passa por configurar os painéis de privacidade da conta do Google para apagar históricos automaticamente, mas também por buscar alternativas que respeitem o usuário:"
            "Substituir o Google Search pelo DuckDuckGo ou Brave Search.?"
            "Trocar o navegador Chrome pelo Firefox ou Brave ou o helium."
            "Migrar de e-mails corporativos para serviços com criptografia de ponta a ponta, como o ProtonMail."
            "O Google oferece ferramentas fantásticas que facilitam a vida moderna, e ninguém precisa se isolar em uma caverna digital. No entanto, é fundamental encarar esses serviços com os olhos abertos: a conveniência que o Google entrega tem um preço alto, e ele está sendo pago com a sua privacidade."
            "quer saber as alternativas das lojas de aplicaitivos do android?"

           

        )

    # trabalho
    if "alternativa das lojas de aplicativo do android" in texto or "entao mostre as alternativas as lojas de apps " in texto or "mostre as altrenativas as lojas de aplicativos do android" in texto:
        return (
            f"{prefixo_nome}"
            "1. F-Droid (A Campeã da Privacidade) "
            "Se o seu foco principal é privacidade e código aberto, o F-Droid é a escolha definitiva. "
            "O que é: Uma loja comunitária que hospeda exclusivamente aplicativos FOSS (Free and Open Source Software - Softwares Livres e de Código Aberto). "
            "Vantagens: Nenhum aplicativo rastreia você ou possui anúncios abusivos. A própria loja não exige conta para ser usada. Se um aplicativo contiver elementos que possam rastrear o usuário, o F-Droid avisa explicitamente com uma tag de 'recursos indesejados'."
            "Ideal para: Entusiastas de privacidade, nerds de tecnologia e quem quer apps totalmente limpos."
            "2. Aurora Store (A Play Store, sem o Google)"
            "Quer os aplicativos comuns do dia a dia (como WhatsApp, Instagram, apps de banco), mas não quer usar a conta do Google ou os serviços do Google no celular? A Aurora Store resolve isso."

            "O que é: Um cliente alternativo (uma 'fachada') para a própria Google Play Store."
            "Vantagens: Ela baixa os arquivos diretamente dos servidores da Google Play, mas permite que você faça isso de forma anônima, sem precisar logar com uma conta Google. Ela também mostra quais rastreadores (trackers) estão embutidos em cada app antes de você baixar."
            "Ideal para: Quem quer 'desgooglizar'' o celular, mas ainda depende de aplicativos comerciais populares."
            "⚠️ Dicas Importantes de Segurança ao Sair da Play Store"
             "Ao usar lojas alternativas, você se torna o responsável pela sua própria segurança. Fique atento a estes pontos:"

            "Ative as fontes desconhecidas com critério: O Android vai pedir permissão para que o seu navegador ou a nova loja instalem aplicativos. Conceda a permissão apenas para as lojas confiáveis listadas acima."

            "Cuidado com pirataria: Lojas que prometem 'aplicativos pagos de graça' geralmente distribuem pacotes modificados com vírus, malwares ou spywares roubadores de dados (especialmente senhas de banco). Evite-as."

            "Mantenha os apps atualizados: Lojas como F-Droid e Aurora Store gerenciam atualizações automaticamente, mas se você baixar um APK avulso da internet, precisará atualizá-lo manualmente no futuro para corrigir falhas de segurança."
            "quer que eu liste o melhores apps do f-droid"
        )

    # comparações diretas
    if "liste os apps do fdroid" in texto and "fale quais são os melhores apps do fdroid" in texto:
        return (
            f"{prefixo_nome}"
            "O F-Droid é uma mina de ouro para quem busca aplicativos leves, totalmente gratuitos, sem anúncios e que respeitam a sua privacidade. Como todos têm código aberto (open-source), a comunidade audita constantemente o que acontece por baixo dos panos."
            "Os melhores e mais indispensáveis aplicativos do F-Droid dividem-se nas seguintes categorias: "
            "📺 Entretenimento e Mídia (Sem Anúncios)"
"NewPipe ou LibreTube: Permitem assistir a vídeos do YouTube sem anúncios, com reprodução em segundo plano (com a tela desligada) e opção de baixar vídeos ou áudios. Tudo isso sem precisar logar em uma conta Google."

"RiMusic ou OuterTune: Excelentes reprodutores de música que utilizam a API do YouTube Music. Você tem acesso a praticamente qualquer música do mundo, de graça, sem anúncios e com uma interface moderna (Material You)."

"AntennaPod: O melhor gerenciador e reprodutor de Podcasts do Android. É extremamente robusto, limpo e não tenta te empurrar assinaturas ou anúncios."
"NetGuard: Um firewall simples. Ele permite que você decida, aplicativo por aplicativo, quem pode acessar a internet (Wi-Fi ou dados móveis). Perfeito para bloquear aquele jogo offline que fica tentando enviar seus dados para servidores externos."
"Obtainium: Um app utilitário fantástico. Ele monitora e atualiza seus aplicativos diretamente de suas fontes originais (como páginas do GitHub dos desenvolvedores), sem precisar de uma loja intermediária."
"navegaçao e mapas"
"Organic Maps: Um substituto incrível para o Google Maps. Ele usa os dados do OpenStreetMap e é focado em navegação 100% offline. Você baixa o mapa do seu estado/país e pode traçar rotas de carro, bicicleta ou caminhada sem gastar um único mega de internet."
"Produtividade e Utilidades"
"Fossify Gallery (e a suíte Fossify): Antigamente conhecidos como 'Simple Mobile Tools', esses apps foram comprados por uma empresa de publicidade, mas a comunidade salvou o código e criou a linha Fossify. A Fossify Gallery é uma galeria de fotos offline espetacular, rápida e sem anúncios. Há também o Fossify Calendar (Calendário) e Fossify File Manager (Gerenciador de Arquivos)."
"Breezy Weather: Um aplicativo de previsão do tempo lindo, altamente personalizável, com widgets modernos e que não vende seus dados de localização para empresas de marketing (como a maioria dos apps de clima comerciais faz)."
"KeePassDX: Um gerenciador de senhas local. Ele não guarda suas senhas na nuvem de terceiros; cria um banco de dados fortemente criptografado no seu próprio aparelho, garantindo que só você tenha acesso."
"Markor: Para quem gosta de fazer anotações. Ele usa texto puro e formatação Markdown. É extremamente leve e salva os arquivos diretamente na memória do celular, facilitando o backup."
"💡 Uma dica de ouro para usar o F-Droid:"
"A interface padrão do aplicativo do F-Droid é um pouco datada e lenta. Se você quiser uma experiência muito mais moderna (parecida com a Google Play Store atual), procure por Neo Store ou Droidify dentro do próprio F-Droid. Eles são 'clientes alternativos' que usam o mesmo catálogo do F-Droid, mas oferecem um visual lindo, buscas rápidas e atualizações mais fluidas."
"quer saber o que é linux?"
        )

    if "linux" in texto and ("o que é linux" in texto or "o que é o linux" in texto):
        return (
            f"{prefixo_nome}"
            "Falar de privacidade e de aplicativos de código aberto (como os do F-Droid) inevitavelmente nos leva ao 'chefão' desse movimento: o Linux.. "
            "Se o F-Droid e as lojas alternativas são a sua declaração de independência do Google no celular, o Linux é a sua carta de alforria da Microsoft (Windows) e da Apple (macOS) no computador. "
            "Aqui está um panorama de por que o Linux é o pilar da soberania digital e como ele funciona hoje:"
            "Diferente do Windows, o Linux não é um sistema operacional único feito por uma só empresa. Ele é um núcleo (kernel) de código aberto."
            "Várias pessoas, comunidades e empresas pegam esse núcleo, juntam com uma interface visual, ferramentas e programas, e criam um sistema completo pronto para uso. Essas diferentes versões são chamadas de Distribuições (ou carinhosamente, Distros)."
            "A grande ironia: Se você usa o Android, você já usa Linux! O sistema do Google é baseado no núcleo Linux, embora modificado e cercado pelas ferramentas proprietárias da gigante das buscas."
            "Por que mudar para o Linux?"
            "Se o seu objetivo é fugir do rastreamento e ter controle real sobre sua máquina, o Linux oferece três pilares:"
            "Privacidade Absoluta: Distros Linux focadas em desktop não têm telemetria abusiva. O sistema não fica analisando o que você digita para te mandar anúncios, não escuta seu microfone em segundo plano e não envia relatórios para nenhuma megacorporação."
            "Controle e Transparência: No Linux, se você não gosta de uma função, você pode desativá-la ou desinstalá-la. O sistema é seu. Não existem atualizações forçadas que reiniciam seu computador no meio do trabalho."
            "Revitalização de PCs Antigos: O Windows 11 impôs barreiras de hardware pesadas, deixando muitos computadores bons para trás. O Linux é extremamente leve. Ele pode transformar um notebook de 8 anos atrás que estava travando com Windows em uma máquina rápida e perfeitamente utilizável para o dia a dia."
            "As Melhores 'Portas de Entrada' (Para Iniciantes)"
   "Esqueça o mito de que o Linux é só uma tela preta com linhas de comando para hackers. Hoje, as distros modernas são tão bonitas e fáceis de usar quanto o Windows ou o macOS. As melhores para começar são:"
   	
    "Linux Mint ele é essencial para	Quem está saindo do Windows	A interface visual é extremamente parecida com a do Windows (menu iniciar, barra de tarefas). É super estável e já vem pronto para o uso."
    ".Pop!_OS ele foi criado para atender os Criadores de conteúdo, programadores e gamers. ele é Feito por uma empresa que vende computadores (System76). Tem excelente suporte para placas de vídeo modernas (Nvidia/AMD) e gerenciamento de janelas fantástico.(curiosidade essa é a distro que o caio 'criador desse chatbot usava')."
    "Ubuntu é a distro mais conhecida do mundo ele é recomendado Quem quer compatibilidade máxima e tambem é extremamente estavel e Se um programa ou tutorial existe para Linux, com certeza ele funciona no Ubuntu."
    "Fedora ele é recomendado para 	Quem quer tecnologia de ponta e um sistema extremamente atualizado e protegido contra falhas de segurança ela é extremamente recomendada e ela é a distro usada pelo próprio criador do Linux (Linus Torvalds). Traz sempre as tecnologias mais modernas e visuais limpos, sendo muito robusto."

    "O Elefante na Sala: E os Programas e Jogos?"
    "Esse costumava ser o ponto fraco do Linux, mas o cenário mudou drasticamente:"
    "Programas do Dia a Dia: Navegadores (Firefox, Chrome, Brave), Spotify, VLC, Discord e ferramentas de escritório (LibreOffice, OnlyOffice) funcionam nativamente e com um clique na 'loja de apps do sistema.'"
    "Softwares Profissionais: Esse ainda é o calcanhar de Aquiles. Adobe Photoshop/Premiere e o Microsoft Office nativo não rodam no Linux. A comunidade usa alternativas excelentes (GIMP, DaVinci Resolve, Inkscape), mas quem depende estritamente das ferramentas Adobe/Microsoft pode encontrar barreiras."
    "Jogos (A Grande Virada): Graças à Valve (dona da Steam) e ao projeto Proton, o Linux se tornou uma plataforma de jogos espetacular. Hoje, a esmagadora maioria dos jogos da Steam roda no Linux com o mesmo desempenho (ou melhor) que no Windows. Apenas jogos com sistemas de anti-cheat muito invasivos a nível de kernel (como Valorant ou League of Legends) costumam dar problemas."
    "Mudar para o Linux exige uma pequena curva de aprendizado e a disposição para testar coisas novas, mas a recompensa é um computador que trabalha para você — e não para uma corporação que quer minerar seus dados."
    "quer alternativas ao microsoft office?"

        )

    if "alternativas ao microsoft office" in texto and ("ms office" in texto or "microsoft office" in texto):
        return (
            f"{prefixo_nome}"
            "Se você está querendo se livrar da assinatura do Microsoft 365 (antigo MS Office) ou simplesmente busca alternativas que respeitem mais a sua privacidade e o seu bolso, o mercado hoje oferece opções excelentes."
            "As alternativas dividem-se em duas categorias: locais/offline (focadas em privacidade e controle) e na nuvem (focadas em colaboração). "
            "Alternativas Locais (Para instalar no PC / Linux / Mac e ate o windows)"
            "Se você não quer seus documentos salvos nos servidores de terceiros e prefere o bom e velho software instalado na máquina, estas são as melhores opções:"
            "1. OnlyOffice (A melhor compatibilidade com o formato da Microsoft)"
            "O OnlyOffice é, atualmente, um dos favoritos de quem migra do MS Office. Ele foi construído desde o início pensando na compatibilidade com os formatos .docx, .xlsx e .pptx. "
            "Vantagens: A interface é moderna, limpa e usa o sistema de abas (como um navegador web), permitindo que você edite um texto, uma planilha e um slide na mesma janela. A fidelidade visual ao abrir arquivos criados no Microsoft Office é a maior do mercado."
            "Preço: Gratuito e de Código Aberto (Open Source) para uso pessoal."
            "disponível para: Windows, Mac, Linux, Android e iOS."
            "2 LibreOffice (O campeão do Código Aberto e da Privacidade)"
  "O LibreOffice é o sucessor espiritual do antigo OpenOffice. É a suíte padrão de quase todas as distribuições Linux e o bastião da soberania digital."
  "Vantagens: É extremamente poderoso e possui recursos avançados que batem de frente com o Word e o Excel. Por ser 100% focado em privacidade, ele não coleta telemetria oculta dos seus dados."
  "Desvantagens: A interface visual padrão parece um pouco antiga (lembra o Office 2003/2007), embora possa ser personalizada para o visual moderno de 'faixa de opções' (Ribbon). Às vezes, planilhas extremamente complexas ou documentos com formatações exóticas vindos do MS Office podem desconfigurar um pouco."
  "Preço: 100% Gratuito e Livre."
  "Disponível para: Windows, Mac e Linux."
  "usado peo criador do chatbot"
  "para guardar esses arquivos na nuvem o recomendado pelo criador do chat bot é o proton drive"
  "O Proton Drive é a resposta do ecossistema Proton (famoso pelo ProtonMail) ao Google Drive e ao Microsoft OneDrive. Ele nasceu com uma missão clara: oferecer armazenamento em nuvem onde a privacidade não é uma opção configurável, mas a regra de fábrica."
  "Se você está buscando uma alternativa para proteger seus arquivos, fotos e documentos confidenciais do rastreamento de Big Techs, aqui está tudo o que você precisa saber sobre ele:"
  "O Grande Diferencial: Criptografia de Ponta a Ponta (Zero-Knowledge)"
"No Google Drive ou no OneDrive, os arquivos são criptografados nos servidores deles, mas as empresas possuem as chaves de descriptografia. Isso significa que, se um algoritmo do Google decidir escanear seus arquivos ou se houver uma ordem judicial, eles podem ler tudo o que você guardou."

"No Proton Drive, a segurança funciona sob o princípio de Conhecimento Zero (Zero-Knowledge):"

"Os arquivos são criptografados no seu dispositivo (computador ou celular) antes de serem enviados para a nuvem."

"A Proton não possui a chave para abrir seus arquivos. Se eles fossem intimados por um governo ou invadidos por hackers, tudo o que veriam seria um amontoado de códigos ilegíveis."

"Até mesmo os metadados (como o nome do arquivo, o tamanho e a data de criação) são criptografados."
"recursos Principais"
"O Proton Drive evoluiu de um simples cofre de arquivos para uma suíte de produtividade mais robusta:"

"Sincronização de Fotos (Mobile): Aplicativos excelentes para Android e iOS que fazem o backup automático das fotos da sua galeria diretamente para a nuvem criptografada, servindo como alternativa ao Google Fotos."

"Proton Docs (Editor de Texto): Integrado diretamente ao Proton Drive, permite criar e editar documentos de texto com criptografia de ponta a ponta. Você pode, inclusive, colaborar em tempo real com outras pessoas de forma totalmente segura."

"Compartilhamento Seguro: Você pode criar links para compartilhar arquivos com pessoas que não usam o Proton. Para maior segurança, é possível proteger o link com uma senha e definir uma data de expiração para o link parar de funcionar."

"Sincronização para Computador: Aplicativos nativos para Windows e macOS que criam uma pasta no seu computador, sincronizando seus arquivos automaticamente em segundo plano."

"jurisdição Suíça"
"A Proton tem sede na Suíça, o que traz uma camada extra de proteção legal. O país não faz parte dos acordos de espionagem em massa de inteligência (como os Five Eyes) e possui algumas das leis de privacidade de dados mais rígidas do planeta. Qualquer solicitação de dados precisa passar por um tribunal suíço."

"Onde estão as limitações? (O Lado Negativo)"
"Como a privacidade absoluta exige concessões, o Proton Drive tem alguns pontos que podem incomodar quem está acostumado com o ecossistema do Google:"

"Espaço Gratuito Limitado: O plano gratuito oferece apenas 5 GB de armazenamento (compartilhados com o ProtonMail e o Proton Calendar), enquanto o Google Drive oferece 15 GB. Para ter mais espaço (como 200 GB ou 2 TB), é necessário assinar um plano pago."

"Busca Limitada: Como o servidor não consegue ler o conteúdo dos seus arquivos, o Proton Drive não consegue fazer buscas de termos dentro de documentos PDF ou Word, como o Google faz. Você só consegue buscar pelo nome do arquivo."

"Visualização de Arquivos Pesados: Abrir arquivos grandes diretamente no navegador ou aplicativo pode ser um pouco mais lento, já que o seu dispositivo precisa baixar o arquivo e descriptografá-lo localmente antes de exibi-lo na tela."
"Vale a pena usar?"
"Sim, absolutamente: Se você lida com documentos fiscais, PDFs de contratos, fotos pessoais sensíveis, backups de senhas ou qualquer arquivo que você não queira que algoritmos corporativos fiquem bisbilhotando."

"Talvez não de forma exclusiva: Se você precisa armazenar terabytes de arquivos de mídia pesados (como edição de vídeo) e não quer pagar por isso, ou se depende de ferramentas de colaboração em tempo real gigantescas com dezenas de pessoas simultaneamente."
" eu tenho iphone quer saber tem alternativas para iphone tambem "

        )

    # pc fraco / hardware
    if (
        "tem alternativas para o iphone" in texto
        or "tem para iphone" in texto
        or "eu tenho iphone o que eu faço" in texto
        or "eu tenho um iphone quais sao as alternativas" in texto
        or "quais são as alternativas" in texto
    ):
        return (
            f"{prefixo_nome}"
            " No iPhone (iOS), o cenário da privacidade e das alternativas muda drasticamente em comparação ao Android. A Apple adota o modelo de 'jardim murado' (walled garden), o que significa que o sistema é muito mais fechado e controlado."
            "Ainda assim, é perfeitamente possível usar as ferramentas focadas em privacidade que discutimos até aqui. Veja como funciona o ecossistema de privacidade no iPhone:"
            ". Lojas de Aplicativos Alternativas (Sideloading)"
"No Android, você instala o F-Droid baixando um arquivo do navegador. No iPhone, isso sempre foi proibido pela Apple... até recentemente."

"A Mudança na Europa (DMA): Por causa de leis da União Europeia, a Apple foi obrigada a liberar lojas de aplicativos de terceiros (como a AltStore PAL e a Epic Games Store) no iPhone. No entanto, essa função é bloqueada geograficamente apenas para moradores da Europa."

"No resto do mundo (incluindo o Brasil): A App Store da Apple continua sendo a única loja oficial. Existem métodos avançados para instalar apps de fora (usando ferramentas no PC como AltStore ou Sideloadly com contas de desenvolvedor), mas eles são complexos, exigem reinstalação a cada 7 dias e não são práticos para o usuário comum."

"A boa notícia: Como a App Store tem regras de segurança rígidas, a maioria dos aplicativos open-source e focados em privacidade cria versões oficiais e as publica diretamente na App Store da Apple."

"2. As Alternativas Disponíveis para iPhone"
"Você pode instalar quase todas as ferramentas de privacidade que mencionamos diretamente da App Store do iOS:"

"☁️ Armazenamento e Produtividade"
"Proton Drive, ProtonMail e Proton Pass: Toda a suíte da Proton possui aplicativos nativos excelentes para o iOS, com suporte a widgets, proteção por Face ID/Touch ID e backup automático de fotos (substituindo o iCloud Drive e o Google Fotos)."

"OnlyOffice Documents: Disponível de graça na App Store para abrir e editar seus arquivos de texto e planilhas localmente no iPhone."

"🗺️ Mapas e Navegação"
"Organic Maps: Está na App Store. Funciona incrivelmente bem no iPhone, permitindo baixar os mapas do OpenStreetMap para navegar offline, sem rastreamento de localização por Big Techs."

"📺 Entretenimento (O calcanhar de Aquiles no iOS)"
"O problema do YouTube: Aplicativos como o NewPipe (que remove anúncios do YouTube) dependem de funções do Android e não existem no iOS."

"A solução no iPhone: Para assistir ao YouTube sem anúncios e com a tela desligada no iPhone sem pagar o Premium, a melhor alternativa é instalar o navegador Brave ou o Orion Browser pela App Store e acessar o YouTube pelo site dentro deles, ativando os bloqueadores de anúncios nativos do navegador.. "
            "?Apple vs. Google: O iPhone é realmente mais privado?"
"A Apple usa a privacidade como seu principal argumento de marketing ('O que acontece no seu iPhone, fica no seu iPhone'). Isso é parcialmente verdade, mas com ressalvas:"

"App Tracking Transparency (ATT): O iOS tem aquela função famosa que pergunta: 'Permitir que o aplicativo rastreie sua atividade?''. Isso quebrou o modelo de negócios do Facebook e do Google no iPhone, impedindo que apps terceiros te vigiem fora deles."

"Criptografia no iCloud: Se você ativar a função Proteção Avançada de Dados nas configurações do seu iCloud, a Apple transforma o iCloud em um sistema de Conhecimento Zero (igual ao Proton Drive). Nem a Apple conseguirá ler seus backups e fotos."

"O modelo de negócios: A Apple ganha dinheiro vendendo aparelhos caros e serviços (música, armazenamento). O Google ganha dinheiro vendendo anúncios baseados nos seus dados. Logo, o incentivo da Apple para te espionar é muito menor."
"porém... A Apple ainda coleta telemetria para os próprios serviços dela, e o Google paga bilhões de dólares anualmente para a Apple para continuar sendo o buscador padrão do Safari. Para ter privacidade real no iPhone, a primeira coisa a fazer é ir em Ajustes > Safari > Buscador e mudar do Google para o DuckDuckGo ou Brave Search."
        )

    # genérico: guia a conversa
    return (
        f"{prefixo_nome}"
        "de nada: "
        
    )


def responder(nome_arquivo, pergunta, nome_usuario):
    # tenta primeiro no arquivo de conhecimento (pergunta exata)
    resposta = buscar_resposta_arquivo(nome_arquivo, pergunta)

    if resposta is not None:
        # se quiser, pode personalizar com o nome aqui também
        return resposta

    # se não achar na base, usa uma resposta guiando a conversa
    return resposta_fallback(pergunta, nome_usuario)
