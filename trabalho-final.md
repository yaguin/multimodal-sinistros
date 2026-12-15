Guia do Trabalho Orientado · LLMs Multimodais

Desenvolvimento de Aplicações Interativas com LLMs Multimodais. Pós-Graduação em IA Generativa e Aplicações com LLMs, PUC Minas, Prof. Maurício Rodrigues da Silva

Trabalho Orientado: Protótipo de Aplicação Interativa Multimodal
Unidades 1 a 6, do primeiro protótipo ao deploy

Neste trabalho, cada aluno ou grupo constrói um protótipo funcional de uma aplicação interativa multimodal: um sistema que recebe imagens, documentos ou áudio, usa um LLM multimodal para resolver um problema real do seu domínio e entrega o resultado numa interface que outra pessoa consegue usar. O trabalho acompanha a disciplina: a cada encontro, o projeto ganha uma peça (a chamada multimodal, a interface, a memória, o RAG, o deploy). Este guia explica como desenvolver, o que entregar e como será avaliado.

Valor do trabalho: 40 pontos. Individual ou em grupo de até 5 pessoas. A avaliação segue os critérios da seção Critérios de avaliação e considera as decisões e as evidências apresentadas no relatório, no repositório e na demonstração.

 

Entrega obrigatória: relatório de desenvolvimento em PDF (com prints das telas) no portal do aluno, com o nome de todos os integrantes e o link do repositório no GitHub. Publicar a aplicação é opcional. Prazo: 16/12/2026. 

 

1. O que é o trabalho
O trabalho acompanha a disciplina: a cada encontro, o projeto ganha uma peça (a chamada multimodal, a interface, a memória, o RAG, o deploy). O ponto de partida recomendado é o projeto-multimodal das aulas: a estrutura, o cliente com retentativa e registro de custo, os prompts versionados e as interfaces já estão prontos. O seu trabalho é trocar o domínio de exemplo pelo seu e tomar (e justificar) as decisões.

O que conta não é o tamanho do sistema, e sim a qualidade das decisões e das evidências: por que este modelo, quanto custa, como você testou, o que acontece quando dá errado. Um protótipo pequeno e bem justificado vale mais do que um sistema grande sem testes.

 

2. Requisitos mínimos (obrigatórios)
Todo trabalho precisa ter os sete itens abaixo. Eles correspondem ao que foi construído nas aulas.

Requisito

O que significa na prática

1. Entrada multimodal

Pelo menos um tipo além de texto (imagem, PDF ou documento, áudio), processado por um LLM multimodal (API ou modelo local)

2. Interface interativa

Gradio ou Streamlit, com mensagens de erro compreensíveis e indicação do que o sistema entendeu

3. Integração segura e econômica

Chaves só no .env ou nos secrets da plataforma (nunca no código ou no repositório); retentativa ou tratamento de erro da API; registro de tokens, latência e custo

4. Prompts e saídas

Prompts versionados em arquivos; saída estruturada validada (Pydantic) quando o resultado alimenta outra etapa

5. Contexto

Se a aplicação conversa: estratégia de memória escolhida e justificada (janela, resumo...). Se usa documentos: RAG ou outra estratégia de contexto justificada

6. Aplicação executável

Roda a partir das instruções do README (localmente basta) e aparece nos prints das telas do relatório. Publicar com um link público é opcional (veja Componentes opcionais)

7. Registro do uso de IA

REGISTRO_IA.md preenchido ao longo do projeto, incluindo as sugestões que você rejeitou ou corrigiu

 

3. Componentes opcionais (diferenciais)
Não são obrigatórios. Escolha um ou dois que façam sentido para o seu problema: um diferencial bem feito e medido vale mais do que vários superficiais.

Publicação com link público (sugestão): o Streamlit Community Cloud é gratuito e publica direto do GitHub (chave em Settings → Secrets). No Hugging Face Spaces, contas novas podem precisar do plano PRO para apps Gradio. Para uma demonstração, o Gradio gera um link temporário de 72 horas com demo.launch(share=True).
RAG multimodal sobre documentos do domínio, com um conjunto de perguntas de teste e acerto@k medido.
Voz: transcrição da fala do usuário e/ou resposta falada.
Comparação de modelos: dois ou mais modelos no mesmo conjunto de teste, com qualidade, latência e custo lado a lado.
Agente com ferramentas: o modelo decide quando buscar, calcular ou consultar uma API (por exemplo, com Pydantic AI ou LangGraph).
Docker: a aplicação roda num contêiner, com Dockerfile no repositório.
Avaliação automatizada: um script que roda o conjunto de teste a cada mudança de prompt ou de modelo.
Revisão humana: regras que mandam casos duvidosos para uma pessoa, como no extrator de notas fiscais.
Publicar não é obrigatório e não tira ponto de quem não publicar. Os planos gratuitos mudam sem aviso e têm limites de memória; se publicar, informe o link no README e no relatório.

 

4. Roteiro de desenvolvimento
Os passos acompanham os encontros. Em cada checkpoint, traga a evidência indicada: é assim que o professor consegue orientar a tempo.

Momento

Passo do projeto

Evidência

Encontro 1

Domínio e problema escolhidos

Um parágrafo: problema, usuários e dados

Encontro 2

Chamada multimodal com um dado do seu domínio

Repositório criado, primeira chamada, REGISTRO_IA.md iniciado

Encontro 3

Interface e memória

App rodando com o seu domínio; estratégia de memória escolhida

Encontro 4 (RAG, Parte 1)

Arquitetura desenhada

Desenho da arquitetura RAG e 10 perguntas de teste

RAG, Parte 2

Contexto com documentos (se aplicável)

Documentos indexados, acerto@k medido, decisões de chunk e busca

Arquitetura e Deploy

Custos, segurança e execução

Estimativa de custo, riscos listados, README que roda do zero; link publicado, se optar por publicar

Entrega final

Protótipo completo

Os entregáveis da seção Entregáveis

 

Teste cedo a instalação do zero, a partir do README, em outro computador ou com um colega: é o que revela dependências esquecidas e chaves fora do .env. Se optar por publicar, não deixe para a última semana.

 

5. Estrutura recomendada do repositório
Pasta ou arquivo

Conteúdo

README.md

O que é, como instalar e rodar do zero, prints de tela e, se houver, o link da aplicação publicada

src/

A lógica: cliente do modelo, esquemas, prompts, contexto, RAG (se houver)

app/

A interface (Gradio ou Streamlit), só orquestrando o que está em src/

prompts/

Prompts versionados (v1, v2...), com o que mudou entre as versões

dados/exemplos/

Alguns exemplos para testar, sem dados pessoais

testes/ ou avaliacao/

Conjunto de teste (entradas e respostas esperadas) e o script que mede

REGISTRO_IA.md

Registro do uso de assistentes de IA

.env.example e requirements.txt

Nomes das variáveis (sem valores) e dependências com versão

Dockerfile (opcional)

Para rodar em contêiner

 

Nunca envie o arquivo .env, chaves de API, a pasta .venv, modelos baixados (.modelos/) nem índices gerados (dados/indice/). Confira o .gitignore antes do primeiro commit. Uma chave publicada no GitHub deve ser revogada imediatamente.

 

6. Entregáveis
São obrigatórios apenas os dois itens abaixo:

Link do repositório no GitHub: público, ou privado com acesso ao professor, na estrutura recomendada acima e com um README que permite instalar e rodar do zero.
Relatório de desenvolvimento em PDF, entregue no portal do aluno, com o nome de todos os integrantes e o link do repositório na primeira página, seguindo o roteiro da próxima seção: objetivo, problema, metodologia, prints das telas da aplicação funcionando, resultados, custos e riscos.
Opcional (não faz parte da entrega obrigatória): link da aplicação publicada (Streamlit Community Cloud, Hugging Face Spaces ou outro). Se publicar, coloque o link no README e na identificação do relatório.

Em grupo, apenas um integrante envia o relatório no portal, com o nome de todos. Não é preciso informar o que cada pessoa fez.

7. Roteiro do relatório técnico
O relatório tem de 5 a 8 páginas e começa obrigatoriamente pelo objetivo do projeto, pelo problema que ele resolve e pela metodologia, e mostra a aplicação funcionando com prints das telas.

Seção

O que responder

Identificação

Título do projeto, nome de todos os integrantes, link do repositório no GitHub e, se houver, link da aplicação publicada

1. Objetivo do projeto

O que a aplicação faz, em um parágrafo, e o resultado esperado para o usuário

2. Problema que resolve

Qual problema, para quem, como é resolvido hoje e por que a solução precisa ser multimodal

3. Metodologia

Como o projeto foi construído, nas subseções 3.1 a 3.6

3.1 Dados

Origem, quantidade, tipos (imagem, PDF, áudio), cuidados com privacidade e direitos autorais

3.2 Arquitetura

Diagrama com as peças (interface, src, modelo, índice) e o caminho de uma requisição

3.3 Modelos

Qual modelo, por quê (qualidade, latência, custo); alternativas testadas ou consideradas

3.4 Prompts e testes

Versões do prompt e conjunto de teste (pelo menos 10 casos), com o critério de acerto

3.5 Contexto

Estratégia de memória e/ou RAG: chunk, busca, figuras (quando houver)

3.6 Execução e telas

Como rodar (passos do README); prints das telas principais com legenda, incluindo um caso real e um caso de erro; se publicou, onde e com quais limitações

4. Resultados

Resultados dos testes e da comparação entre versões ou modelos; acerto@k, se houver RAG

5. Custos

Custo por chamada e por mês num cenário de uso explícito (ex.: 50 usuários, 10 perguntas por dia), com a conta

6. Segurança e riscos

Credenciais, dados que saem do computador, injeção de prompt, alucinação, o que o app faz quando erra

7. Uso de IA

Resumo do REGISTRO_IA.md: onde ajudou, o que foi recusado e por quê

8. Limitações e próximos passos

O que falta para virar produto

 

8. Critérios de avaliação (40 pontos)
Os critérios seguem o plano de ensino. Em cada um, a nota considera a evidência apresentada no relatório, no repositório e na demonstração.

Critério

O que se espera para a nota máxima

Problema e escolha do modelo

Problema real e bem delimitado; uso da multimodalidade justificado; modelo escolhido por qualidade, latência e custo, com alternativa comparada

Integração com APIs

Chaves protegidas; tratamento de erros e limites; registro de tokens e custo; estimativa de custo mensal com a conta

Prompts e qualidade das saídas

Prompts versionados; conjunto de teste com pelo menos 10 casos; resultados medidos e comparação entre versões ou modelos

Funcionalidade e usabilidade

Aplicação funciona no caso real e mostra o que entendeu; trata erros com clareza; contexto (memória ou RAG) adequado e justificado

Arquitetura e código

Repositório organizado (src/ e app/ separados), README que permite instalar e rodar do zero, prints das telas no relatório. Publicar é opcional e não muda a nota

Uso transparente de IA

REGISTRO_IA.md preenchido ao longo do projeto, com sugestões rejeitadas e o motivo

Comunicação

Relatório claro, com prints das telas, e demonstração objetiva, dentro do tempo

 

9. Regras
Formato: individual ou em grupo de até 5 pessoas. Grupos maiores precisam de autorização do professor.
Dados: sem dados pessoais (rostos, nomes, CPF, documentos de clientes), nem documentos sigilosos da sua empresa. As APIs de plano gratuito podem usar os dados enviados. Use dados públicos, sintéticos ou anonimizados.
Código de terceiros: pode ser usado, citando a fonte no README (inclusive o projeto das aulas).
Assistentes de IA: permitidos e incentivados, com registro no REGISTRO_IA.md. Você responde por todo o código entregue: explique qualquer trecho se perguntado.
Atrasos: [preencher: política de atraso].
Dúvidas: traga nos checkpoints em sala ou pelo canal da disciplina no portal.
10. Ideias de projeto
O melhor tema é um problema que você conhece. Se precisar de um ponto de partida:

Domínio

Ideia

Multimodalidade

Finanças pessoais e empresas

Leitor de notas fiscais e recibos que classifica despesas e alerta para inconsistências

Imagem e PDF

Manutenção e indústria

Assistente que responde dúvidas sobre manuais técnicos, mostrando a figura da fonte

PDF com figuras e RAG

Imóveis e vistorias

Gerador de laudo a partir de fotos de cômodos, com checklist estruturado

Imagem e saída estruturada

Educação

Corretor de exercícios manuscritos com explicação do erro

Imagem e texto

Atendimento

Assistente por voz que consulta a FAQ e a política da empresa

Áudio e RAG

Varejo

Busca de produtos por foto num catálogo

Imagem e embeddings

Jurídico e compliance

Comparador de cláusulas entre versões de contratos públicos

PDF e saída estruturada

 

11. Dicas e erros comuns
Comece pelo conjunto de teste: 10 entradas reais com a resposta esperada. Sem ele, não dá para dizer se uma mudança melhorou.
Escopo pequeno e completo vence escopo grande e pela metade: um fluxo funcionando de ponta a ponta.
Meça o custo desde o início com o registro de uso (logs/uso.csv); a estimativa mensal sai daí.
Mostre o que o sistema entendeu na interface (campos extraídos, fontes citadas): é o que dá confiança ao usuário.
Planeje a falha: sem internet, API fora do ar, cota esgotada, arquivo ilegível. O que o usuário vê?
Faça commits pequenos e frequentes, com mensagens claras: o histórico também é evidência de desenvolvimento.
Tire os prints ao longo do projeto, não só no fim: telas de versões diferentes mostram a evolução. Se optar por publicar, publique cedo e teste o link no celular.
12. Guia de publicação (opcional)
Opcional (não faz parte da entrega obrigatória). Esta seção é para quem quiser um link público. Antes de publicar, a aplicação precisa rodar no seu computador a partir do README. Publicar não muda a nota.

Antes de publicar: o que muda fora do seu computador
Só vai o que está no GitHub: o que está no .gitignore (.env, .venv, .modelos/, dados/indice/) não existe no servidor. A chave vai nos secrets da plataforma, e o índice do RAG precisa ser criado quando o app inicia, a partir de alguns documentos de exemplo versionados.
requirements.txt completo, com as versões, na raiz do repositório. Pacote faltando é o erro mais comum.
Caminhos relativos ao arquivo, com barra normal, como Path(__file__).parent / "dados". Nunca C:\Users\... (o servidor é Linux).
Arquivos gravados durante o uso podem sumir quando o app reinicia ou dorme (por exemplo, historico/*.json e logs/uso.csv). Para a demonstração isso basta; não guarde nada importante só ali.
Memória limitada (de 1 a 3 GB, aproximadamente): prefira embeddings por API (EMBEDDINGS=gemini) a modelos locais grandes.
Link público significa que qualquer pessoa pode gastar a sua cota. Use uma chave só para o projeto, com limite de gastos, e revogue depois da correção. Nada de dados pessoais nos exemplos.
Opção 1 (recomendada): Streamlit Community Cloud
Gratuito, sem cartão, e publica direto do GitHub. Serve apenas para apps em Streamlit.

Suba o projeto para o GitHub (repositório público é o mais simples) e confira que o .env e o .streamlit/secrets.toml não foram enviados.
Acesse share.streamlit.io e entre com a conta do GitHub, autorizando o acesso aos repositórios.
Clique em Create app e depois em Yup, I have an app.
Escolha o repositório, a branch (main) e o Main file path: o caminho do app a partir da raiz, por exemplo app/assistente.py.
Em App URL, escolha o endereço, por exemplo meu-projeto.streamlit.app.
Abra Advanced settings: escolha a mesma versão do Python do seu .venv e cole em Secrets a chave no formato do secrets.toml, por exemplo GROQ_API_KEY = "sua-chave". Salve e publique.
Acompanhe o log que aparece à direita. Erros comuns: ModuleNotFoundError (pacote faltando no requirements.txt) e chave não encontrada (Secrets vazio ou com outro nome).
Teste o link no celular ou em outro computador e coloque-o no README e no relatório. Cada push no GitHub atualiza o app automaticamente.
O st.secrets lê os Secrets da plataforma, e as chaves de nível raiz também viram variáveis de ambiente: o código do tutorial (ler_chave) funciona sem mudança.

O app dorme depois de 12 horas sem acesso. Quem abrir o link clica no botão para acordá-lo e espera cerca de 30 segundos. Antes de uma demonstração, abra o link com antecedência.

 

Opção 2: Hugging Face Spaces (apps Gradio)
Desde meados de 2026, há muitos relatos de contas novas no plano gratuito em que o hardware CPU Basic para Gradio pede o plano PRO; contas antigas costumam funcionar. Teste cedo e, se a plataforma pedir pagamento, use a Opção 1 ou a 3.

Em huggingface.co, clique em New → Space, dê um nome, escolha o SDK Gradio e o hardware gratuito CPU Basic.
Envie os arquivos do projeto, pelo navegador ou com git push para o repositório do Space. O Space roda o app.py da raiz e instala o requirements.txt da raiz; se o seu app está em app/, crie um app.py na raiz que importa o demo e chama demo.launch().
Em Settings → Variables and secrets, crie um Secret com o nome da chave (por exemplo GROQ_API_KEY). Ele chega ao app como variável de ambiente, e o os.getenv do projeto o encontra.
Acompanhe a aba Logs durante a construção. O link fica em huggingface.co/spaces/seu-usuario/nome-do-space.
Opção 3: link temporário do Gradio (para a demonstração)
Para mostrar o app numa apresentação sem publicar, troque demo.launch() por demo.launch(share=True). O Gradio gera um link público do tipo https://xxxx.gradio.live, que funciona por até 72 horas enquanto o app estiver rodando no seu computador. Não serve como link permanente: não coloque esse link no relatório como aplicação publicada.

Se nada disso funcionar a tempo, tudo bem: os prints das telas no relatório e a demonstração local cumprem a entrega.

 

13. Checklist antes de entregar
Relatório com o nome de todos os integrantes e o link do repositório no GitHub na primeira página
Relatório começa pelo objetivo, pelo problema que resolve e pela metodologia
A aplicação recebe ao menos um tipo de entrada além de texto
Nenhuma chave de API no código, no repositório ou nos prints
Erros da API são tratados e aparecem de forma compreensível na interface
Prompts versionados e conjunto de teste com pelo menos 10 casos, com resultados
Estimativa de custo mensal com a conta explícita
Prints das telas principais no relatório, com um caso real e um caso de erro
README permite instalar e rodar do zero
REGISTRO_IA.md preenchido, com sugestões rejeitadas
Relatório em PDF seguindo o roteiro, e demonstração preparada