#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the static site into docs/ (index.html in English, pt/index.html in Portuguese).
Run: python3 build.py   (standard library only)"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
from data import *  # noqa

ROOT = os.path.dirname(os.path.abspath(__file__))
# works both here (./docs) and inside the repo (site/build.py -> ../docs)
OUT = os.path.join(os.path.dirname(ROOT) if os.path.basename(ROOT) == "site" else ROOT, "docs")
import hashlib


def ver(name):
    with open(os.path.join(OUT, "assets", name), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


esc = lambda s: html.escape(s, quote=False)
attr = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------- strings
T = {
    "en": dict(
        lang="en", locale="en_US",
        title="AriesLinter: test smell detection for Java, as you type",
        desc="AriesLinter flags 17 test smells in Java test code while you type, in VS Code, IntelliJ and any editor that runs Checkstyle. Open source, from research at UFBA.",
        skip="Skip to content", nav_label="Main",
        n_smells="Smells", n_install="Install", n_research="Research", n_github="GitHub",
        menu="Menu", theme="Switch theme", other_lang="Português", other_code="PT",
        h1='Catch test <span class="sq">smells</span> as you write.',
        lede="AriesLinter flags 17 kinds of test smells in your Java tests while you type, in VS Code, IntelliJ and any editor that runs Checkstyle. No test run. No separate analysis step.",
        cta_install="Install", cta_github="View on GitHub",
        facts=["Open source, MIT", "Java 11 or newer", "Built on Checkstyle"],
        research_line='From research at UFBA: <a href="#research">SBES 2025 and SBES CTIC 2026 (honorable mention)</a>',
        ed_label="Example Java test with five test smells underlined and listed in a problems panel",
        ed_example="example", ed_problems="Problems", ed_count="{n} problems",
        how_h="Feedback while you type, not after the commit.",
        how_p="Tools like tsDetect and JNose analyse code that is already written, from a separate step. RAIDE runs in Eclipse and covers two smells. AriesLinter reports through the Checkstyle integration your editor already has, so the smell shows up on the line you are typing.",
        how_a="After the fact", how_a_sub="tsDetect, JNose",
        how_a_steps=["Write the test", "Commit", "Run the tool", "Read the report", "Refactor"],
        how_b="While you write", how_b_sub="AriesLinter",
        how_b_steps=["Write the test, the smell is underlined", "Fix it", "Commit"],
        how_l1="No changes to production code.",
        how_l2="No test execution: it reads the syntax tree.",
        sm_h="The 17 smells it detects.",
        sm_p="Pick one to see a test with the smell, a cleaner version, and how the detector scored on it.",
        sm_bad="With the smell", sm_good="Without it",
        sm_eval="Evaluation", sm_prec="Precision", sm_rec="Recall",
        sm_oracle="{a} test methods with the smell and 10 without, labelled by three researchers.",
        sm_src="Source: Table 1 of the CTIC 2026 paper.",
        in_h="Install in three steps.",
        in_p="The installer finds your editors, downloads the AriesLinter and Checkstyle JARs (SHA-256 checked), writes checkstyle.xml, configures the editor, and ends by running Checkstyle on a sample file to prove the checks work.",
        os_unix="Linux and macOS", os_win="Windows",
        s1="Download the installer", s2="Read it", s3="Run it",
        s2_p="It only talks to GitHub, and every file it downloads is pinned by SHA-256. Read it before you run it.",
        s2_link="Open install.py on GitHub",
        s3_p="Or skip the prompts:",
        req="Needs Java 11 or newer. Python 3.8 or newer is only for the installer.",
        works="Works in", works_more="and anything else that runs Checkstyle with third-party modules, CI included.",
        cli="Command line and CI", cli_note="On Windows, use ; instead of : in the class path.",
        cli_more="Manual setup with Maven and per-editor settings are in the README.",
        in_honest='Installation was the weakest result in our study: 35.3% of participants found it easy. If something fails, <a href="{issues}">open an issue</a>.',
        copy="Copy", copied="Copied",
        re_h="Built in a research lab, measured in the open.",
        re_p="AriesLinter comes from an undergraduate research project at UFBA, funded by PIBIC/CNPq. Two papers describe it, and the data is public.",
        p26_v="SBES CTIC 2026, CBSoft 2026, São Paulo. Honorable mention",
        p26_t="From Reactive to Preventive: Real-Time Test Smell Avoidance with Linting",
        p26_a="Rafael Rocha, Tassio Virginio, Ivan Machado",
        p26_d="Grows the tool to 17 smells and evaluates it twice: accuracy against a hand-built oracle, and a survey of 17 developers.",
        p26_l=["Read the PDF", "Replication package", "Demo video"],
        p25_v="SBES 2025, Tools Track, Recife",
        p25_t="AriesLinter: Sniffing Test Smells Before They Happen",
        p25_a="Rafael Rocha, Eronildo Junior, Tássio Virgínio, Larissa Rocha, Carla Bezerra, Ivan Machado",
        p25_d="The tool paper, with the first version of the linter.",
        p25_l=["Read the paper", "DOI"],
        ac_h="Detection accuracy",
        ac_p="The oracle has 335 test methods from 10 Apache Software Foundation projects. Precision was 1.00 for all 17 smells. Recall was 1.00 for 16 of them. For Mystery Guest it missed one of ten, so recall was 0.90.",
        ac_cav="Each smell was tested on only 10 smelly and 10 clean methods, and the candidates came from JNose before three researchers checked them by hand. A more rigorous study is in preparation.",
        ac_ok="Recall 1.00", ac_mg="Recall 0.90",
        dv_h="What 17 developers said",
        dv_p="Seven undergraduate, seven master's and three PhD students, all from UFBA, recruited by convenience. They installed the tool, tried it on examples, and answered a questionnaire.",
        dv_quote="It prevents the inclusion of smells and eliminates the need to refactor the test code later.",
        dv_who="Participant, survey",
        dv_cav="One university and a small sample: the results do not generalise to industry teams.",
        li_h="What it does not do yet.",
        li=[
            "Tests are recognised by the simple name of the annotation. A fully qualified @org.junit.Test, JUnit 3 and TestNG are not recognised.",
            "Ignored Test finds JUnit 4 @Ignore only. JUnit 5 @Disabled is not detected.",
            "Verbose Test uses a fixed limit of 30 lines.",
            "Some checks have known false positives: Magic Number flags 0 and 1, and Mystery Guest flags @TempDir.",
            "The detectors are static heuristics. Read the output as a lead, not a verdict.",
        ],
        li_more="Full list in the README",
        tm_h="Developed at AriesLab, UFBA.",
        tm_role="Developer of AriesLinter, research student, PIBIC/CNPq",
        tm_adv='Advised by Tássio Virgínio and Ivan Machado. The 2025 paper has six authors; the tool is developed by Rafael.',
        tm_inst="Instituto de Computação, Universidade Federal da Bahia",
        tm_lab="AriesLab",
        ci_h="Cite",
        ci_p="Cite the paper that matches the version you use.",
        cl_h="Run it on the next test you write.",
        cl_p="It takes a few minutes to install, and it only reads your test files.",
        ft_license="MIT License",
        ft_links=["GitHub", "Replication package", "Issues"],
        thousands=",", dec=".",
        wp="https://github.com/viRafael/arieslinter/issues",
    ),
    "pt": dict(
        lang="pt-BR", locale="pt_BR",
        title="AriesLinter: detecção de test smells em Java, enquanto você digita",
        desc="O AriesLinter aponta 17 test smells em código de teste Java enquanto você digita, no VS Code, no IntelliJ e em qualquer editor que rode o Checkstyle. Código aberto, de pesquisa da UFBA.",
        skip="Ir para o conteúdo", nav_label="Principal",
        n_smells="Smells", n_install="Instalar", n_research="Pesquisa", n_github="GitHub",
        menu="Menu", theme="Trocar tema", other_lang="English", other_code="EN",
        h1='Pegue <span class="sq">test smells</span> enquanto escreve.',
        lede="O AriesLinter aponta 17 tipos de test smells nos seus testes Java enquanto você digita, no VS Code, no IntelliJ e em qualquer editor que rode o Checkstyle. Sem rodar os testes. Sem etapa de análise separada.",
        cta_install="Instalar", cta_github="Ver no GitHub",
        facts=["Código aberto, MIT", "Java 11 ou superior", "Construído sobre o Checkstyle"],
        research_line='De pesquisa na UFBA: <a href="#research">SBES 2025 e SBES CTIC 2026 (menção honrosa)</a>',
        ed_label="Exemplo de teste Java com cinco test smells sublinhados e listados em um painel de problemas",
        ed_example="exemplo", ed_problems="Problemas", ed_count="{n} problemas",
        how_h="Feedback enquanto você digita, não depois do commit.",
        how_p="Ferramentas como tsDetect e JNose analisam código que já foi escrito, em uma etapa separada. O RAIDE roda no Eclipse e cobre dois smells. O AriesLinter reporta pela integração com o Checkstyle que o seu editor já tem, então o smell aparece na linha que você está digitando.",
        how_a="Depois do fato", how_a_sub="tsDetect, JNose",
        how_a_steps=["Escrever o teste", "Commit", "Rodar a ferramenta", "Ler o relatório", "Refatorar"],
        how_b="Enquanto você escreve", how_b_sub="AriesLinter",
        how_b_steps=["Escrever o teste, o smell fica sublinhado", "Corrigir", "Commit"],
        how_l1="Nenhuma mudança no código de produção.",
        how_l2="Sem executar testes: ele lê a árvore sintática.",
        sm_h="Os 17 smells que ele detecta.",
        sm_p="Escolha um para ver um teste com o smell, uma versão mais limpa e como o detector se saiu nele.",
        sm_bad="Com o smell", sm_good="Sem o smell",
        sm_eval="Avaliação", sm_prec="Precisão", sm_rec="Recall",
        sm_oracle="{a} métodos de teste com o smell e 10 sem, rotulados por três pesquisadores.",
        sm_src="Fonte: Tabela 1 do artigo do CTIC 2026.",
        in_h="Instale em três passos.",
        in_p="O instalador encontra seus editores, baixa os JARs do AriesLinter e do Checkstyle (com SHA-256 verificado), escreve o checkstyle.xml, configura o editor e termina rodando o Checkstyle em um arquivo de exemplo para provar que as verificações funcionam.",
        os_unix="Linux e macOS", os_win="Windows",
        s1="Baixe o instalador", s2="Leia o script", s3="Execute",
        s2_p="Ele só se comunica com o GitHub, e cada arquivo que ele baixa é fixado por SHA-256. Leia antes de executar.",
        s2_link="Abrir o install.py no GitHub",
        s3_p="Ou pule as perguntas:",
        req="Precisa de Java 11 ou superior. O Python 3.8 ou superior é só para o instalador.",
        works="Funciona em", works_more="e em qualquer outra coisa que rode o Checkstyle com módulos de terceiros, inclusive CI.",
        cli="Linha de comando e CI", cli_note="No Windows, use ; no lugar de : no class path.",
        cli_more="A instalação manual com Maven e as configurações por editor estão no README.",
        in_honest='A instalação foi o resultado mais fraco do nosso estudo: 35,3% dos participantes a acharam fácil. Se algo falhar, <a href="{issues}">abra uma issue</a>.',
        copy="Copiar", copied="Copiado",
        re_h="Feito em um laboratório de pesquisa, medido às claras.",
        re_p="O AriesLinter nasceu de um projeto de iniciação científica na UFBA, com bolsa PIBIC/CNPq. Dois artigos o descrevem, e os dados são públicos.",
        p26_v="SBES CTIC 2026, CBSoft 2026, São Paulo. Menção honrosa",
        p26_t="From Reactive to Preventive: Real-Time Test Smell Avoidance with Linting",
        p26_a="Rafael Rocha, Tassio Virginio, Ivan Machado",
        p26_d="Amplia a ferramenta para 17 smells e a avalia duas vezes: acurácia contra um oráculo feito à mão e uma pesquisa com 17 desenvolvedores. O artigo está em inglês.",
        p26_l=["Ler o PDF", "Pacote de replicação", "Vídeo de demonstração"],
        p25_v="SBES 2025, Trilha de Ferramentas, Recife",
        p25_t="AriesLinter: Sniffing Test Smells Before They Happen",
        p25_a="Rafael Rocha, Eronildo Junior, Tássio Virgínio, Larissa Rocha, Carla Bezerra, Ivan Machado",
        p25_d="O artigo da ferramenta, com a primeira versão do linter.",
        p25_l=["Ler o artigo", "DOI"],
        ac_h="Acurácia da detecção",
        ac_p="O oráculo tem 335 métodos de teste de 10 projetos da Apache Software Foundation. A precisão foi 1,00 nos 17 smells. O recall foi 1,00 em 16 deles. No Mystery Guest ele deixou passar um de dez, então o recall foi 0,90.",
        ac_cav="Cada smell foi testado em apenas 10 métodos com o smell e 10 sem, e os candidatos vieram do JNose antes de três pesquisadores conferirem à mão. Um estudo mais rigoroso está em preparação.",
        ac_ok="Recall 1,00", ac_mg="Recall 0,90",
        dv_h="O que 17 desenvolvedores disseram",
        dv_p="Sete graduandos, sete mestrandos e três doutorandos, todos da UFBA, recrutados por conveniência. Eles instalaram a ferramenta, testaram em exemplos e responderam a um questionário.",
        dv_quote="Ele impede que os smells entrem e elimina a necessidade de refatorar o código de teste depois.",
        dv_who="Participante da pesquisa",
        dv_cav="Uma universidade e uma amostra pequena: os resultados não se generalizam para equipes da indústria.",
        li_h="O que ele ainda não faz.",
        li=[
            "Os testes são reconhecidos pelo nome simples da anotação. @org.junit.Test totalmente qualificado, JUnit 3 e TestNG não são reconhecidos.",
            "O Ignored Test só encontra o @Ignore do JUnit 4. O @Disabled do JUnit 5 não é detectado.",
            "O Verbose Test usa um limite fixo de 30 linhas.",
            "Algumas verificações têm falsos positivos conhecidos: o Magic Number sinaliza 0 e 1, e o Mystery Guest sinaliza @TempDir.",
            "Os detectores são heurísticas estáticas. Leia a saída como uma pista, não como um veredito.",
        ],
        li_more="Lista completa no README",
        tm_h="Desenvolvido no AriesLab, UFBA.",
        tm_role="Desenvolvedor do AriesLinter, estudante de pesquisa, PIBIC/CNPq",
        tm_adv='Orientação de Tássio Virgínio e Ivan Machado. O artigo de 2025 tem seis autores; a ferramenta é desenvolvida por Rafael.',
        tm_inst="Instituto de Computação, Universidade Federal da Bahia",
        tm_lab="AriesLab",
        ci_h="Citar",
        ci_p="Cite o artigo que corresponde à versão que você usa.",
        cl_h="Rode no próximo teste que você escrever.",
        cl_p="Leva poucos minutos para instalar, e ele só lê os seus arquivos de teste.",
        ft_license="Licença MIT",
        ft_links=["GitHub", "Pacote de replicação", "Issues"],
        thousands=".", dec=",",
        wp="https://github.com/viRafael/arieslinter/issues",
    ),
}

# --------------------------------------------------------------- helpers
KW = r"\b(?:class|void|new|throws|throw|try|catch|for|if|return|import|private|public|static|final|extends|int|true|false)\b"
TOKEN = re.compile(
    r"(?P<cm>//[^\n]*)|(?P<st>\"(?:[^\"\\\n]|\\.)*\")|(?P<an>@\w+)|(?P<nu>\b\d+\b)|(?P<kw>" + KW + r")|(?P<ty>\b[A-Z]\w*\b)"
)


def hl(src):
    out, pos = [], 0
    s = esc(src)
    for m in TOKEN.finditer(s):
        out.append(s[pos:m.start()])
        kind = m.lastgroup
        out.append('<span class="%s">%s</span>' % (kind, m.group(0)))
        pos = m.end()
    out.append(s[pos:])
    return "".join(out)


def num(x, t):
    return x.replace(".", t["dec"])


def copy_btn(t):
    return ('<button class="copy" type="button" data-copy aria-label="%s">'
            '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><rect x="5.5" y="5.5" width="8" height="8" rx="1.6" fill="none" stroke="currentColor" stroke-width="1.4"/>'
            '<path d="M10.5 3.5v-.4A1.6 1.6 0 0 0 8.9 1.5H3.6a1.6 1.6 0 0 0-1.6 1.6v5.3a1.6 1.6 0 0 0 1.6 1.6h.4" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'
            '<span class="copy-l">%s</span></button>') % (attr(t["copy"]), esc(t["copy"]))


def codeblock(text, t, label=None):
    return ('<div class="code">%s<pre><code>%s</code></pre>%s</div>'
            % ('<span class="code-label">%s</span>' % esc(label) if label else "", esc(text), copy_btn(t)))


LOGO = ('<svg class="logo-mark" viewBox="0 0 32 32" width="30" height="30" aria-hidden="true">'
        '<rect width="32" height="32" rx="8" fill="var(--accent)"/>'
        '<path d="M9.5 21.5 16 8l6.5 13.5" fill="none" stroke="var(--accent-ink)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M8 26.2q2-3 4 0t4 0 4 0 4 0" fill="none" stroke="var(--accent-ink)" stroke-width="2" stroke-linecap="round"/></svg>')

ICON_WARN = ('<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M8 1.8 14.6 13H1.4z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>'
             '<path d="M8 6.4v3.2M8 11.4v.2" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>')
ICON_ARROW = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M3.5 8h9M8.5 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_EXT = '<svg viewBox="0 0 16 16" width="13" height="13" aria-hidden="true"><path d="M6 3H3.5A1.5 1.5 0 0 0 2 4.5v8A1.5 1.5 0 0 0 3.5 14h8a1.5 1.5 0 0 0 1.5-1.5V10M9.5 2H14v4.5M14 2 7.5 8.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_SUN = '<svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="3.6" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 2.2v2M10 15.8v2M2.2 10h2M15.8 10h2M4.5 4.5l1.4 1.4M14.1 14.1l1.4 1.4M4.5 15.5l1.4-1.4M14.1 5.9l1.4-1.4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
ICON_GH = '<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M8 .2a8 8 0 0 0-2.53 15.59c.4.07.55-.17.55-.38v-1.33c-2.23.48-2.7-1.07-2.7-1.07-.36-.93-.89-1.17-.89-1.17-.73-.5.05-.49.05-.49.8.06 1.23.83 1.23.83.72 1.22 1.88.87 2.34.66.07-.52.28-.87.5-1.07-1.78-.2-3.65-.89-3.65-3.96 0-.87.31-1.59.83-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.22 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.28.82 2.15 0 3.08-1.87 3.76-3.66 3.96.29.25.54.74.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 8 .2"/></svg>'


# --------------------------------------------------------------- sections
def head(t, lang, a):
    en = lang == "en"
    canon = SITE if en else SITE + "pt/"
    return f"""<!doctype html>
<html lang="{t['lang']}" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(t['title'])}</title>
<meta name="description" content="{attr(t['desc'])}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}pt/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{attr(t['title'])}">
<meta property="og:description" content="{attr(t['desc'])}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#140e0a">
<link rel="icon" href="{a}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{a}assets/fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}assets/style.css?v={ver("style.css")}">
<script>
(function(){{var d=document.documentElement;d.classList.add('js');
try{{var s=localStorage.getItem('aries-theme');if(s==='light'||s==='dark')d.setAttribute('data-theme',s);}}catch(e){{}}
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: no-preference)').matches)d.classList.add('motion-ok');}})();
</script>
</head>
<body data-l-copied="{attr(t['copied'])}" data-l-copy="{attr(t['copy'])}" data-l-problems="{attr(t['ed_count'])}">
<a class="skip" href="#main">{esc(t['skip'])}</a>
"""


def nav(t, lang, a):
    other = "pt/" if lang == "en" else "../"
    home = "./" if lang == "en" else "./"
    return f"""<header class="nav" id="top">
  <div class="nav-in">
    <a class="brand" href="{home}" aria-label="AriesLinter">{LOGO}<span>AriesLinter</span></a>
    <nav class="nav-links" id="nav-links" aria-label="{attr(t['nav_label'])}">
      <a href="#smells">{esc(t['n_smells'])}</a>
      <a href="#install">{esc(t['n_install'])}</a>
      <a href="#research">{esc(t['n_research'])}</a>
      <a href="{REPO}" rel="noopener">{esc(t['n_github'])} {ICON_EXT}</a>
    </nav>
    <div class="nav-tools">
      <a class="tool lang" href="{other}" hreflang="{'pt-BR' if lang == 'en' else 'en'}" lang="{'pt-BR' if lang == 'en' else 'en'}" title="{attr(t['other_lang'])}">{t['other_code']}</a>
      <button class="tool theme" type="button" data-theme-toggle aria-label="{attr(t['theme'])}">{ICON_SUN}</button>
      <button class="tool menu" type="button" data-menu aria-expanded="false" aria-controls="nav-links"><span class="menu-bars" aria-hidden="true"></span><span class="sr">{esc(t['menu'])}</span></button>
    </div>
  </div>
</header>
"""


def editor(t):
    problems = [
        ("mg", 5, "Mystery Guest:", " Test instantiates external resource 'File', use mocks or in-memory alternatives instead."),
        ("st", 6, "Sleepy Test", " detected: never use 'sleep' in tests."),
        ("mn", 6, "Magic number", " detected: use a variable with a self-explanatory name instead of the number"),
        ("rp", 7, "Redundant Print", " detected: method 'println', remove it"),
        ("ra", 8, "Redundant Assertion:", " 'assertTrue' compares identical values, remove it."),
    ]
    lines = [
        '<span class="kw">class</span> <span class="ty">UserServiceTest</span> {',
        "",
        '    <span class="an">@Test</span>',
        '    <span class="kw">void</span> <span class="fn">loginKeepsSession</span>() <span class="kw">throws</span> <span class="ty">Exception</span> {',
        '        <span class="ty">File</span> users = <span class="sq" data-p="mg"><span class="kw">new</span> <span class="ty">File</span>(<span class="st">"data/users.csv"</span>)</span>;',
        '        <span class="sq" data-p="st">Thread.sleep</span>(<span class="sq" data-p="mn"><span class="nu">500</span></span>);',
        '        <span class="sq" data-p="rp">System.out.println</span>(<span class="st">"logged in"</span>);',
        '        <span class="sq" data-p="ra">assertTrue(<span class="kw">true</span>)</span>;',
        "    }",
        "}",
    ]
    code = "".join('<span class="line"><span class="ln" aria-hidden="true">%d</span><span class="tx">%s</span></span>' % (i + 1, l) for i, l in enumerate(lines))
    plist = "\n".join(
        '<li data-p="%s"><span class="pi">%s</span><span class="pt"><b>%s</b>%s</span><span class="pl">UserServiceTest.java:%d</span></li>'
        % (p, ICON_WARN, esc(b), esc(r), ln) for p, ln, b, r in problems)
    return f"""<div class="editor" data-editor role="img" aria-label="{attr(t['ed_label'])}">
  <div class="ed-bar"><span class="ed-dots" aria-hidden="true"><i></i><i></i><i></i></span><span class="ed-tab">UserServiceTest.java</span><span class="ed-ex">{esc(t['ed_example'])}</span></div>
  <pre class="ed-code" aria-hidden="true"><code>{code}</code></pre>
  <div class="ed-prob" aria-hidden="true">
    <div class="ed-ph"><span>{esc(t['ed_problems'])}</span><span class="ed-count" data-count>{esc(t['ed_count'].format(n=5))}</span></div>
    <ul>{plist}</ul>
  </div>
</div>"""


def hero(t):
    facts = "".join("<li>%s</li>" % esc(f) for f in t["facts"])
    return f"""<section class="hero" aria-labelledby="h1">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 id="h1" class="enter" style="--d:0ms">{t['h1']}</h1>
      <p class="lede enter" style="--d:90ms">{esc(t['lede'])}</p>
      <div class="actions enter" style="--d:170ms">
        <a class="btn btn-primary" href="#install">{esc(t['cta_install'])} {ICON_ARROW}</a>
        <a class="btn btn-ghost" href="{REPO}" rel="noopener">{ICON_GH} {esc(t['cta_github'])}</a>
      </div>
      <ul class="facts enter" style="--d:230ms">{facts}</ul>
      <p class="rline enter" style="--d:280ms">{t['research_line']}</p>
    </div>
    <div class="hero-ed enter" style="--d:140ms">{editor(t)}</div>
  </div>
</section>
"""


def how(t):
    a = "".join('<li>%s</li>' % esc(s) for s in t["how_a_steps"])
    b = "".join('<li>%s</li>' % esc(s) for s in t["how_b_steps"])
    return f"""<section class="sec how" id="how" aria-labelledby="how-h">
  <div class="wrap how-grid">
    <div>
      <h2 id="how-h">{esc(t['how_h'])}</h2>
      <p class="sec-p">{esc(t['how_p'])}</p>
      <ul class="plain"><li>{esc(t['how_l1'])}</li><li>{esc(t['how_l2'])}</li></ul>
    </div>
    <div class="tracks">
      <div class="track track-a"><div class="track-h"><b>{esc(t['how_a'])}</b><span>{esc(t['how_a_sub'])}</span></div><ol>{a}</ol></div>
      <div class="track track-b"><div class="track-h"><b>{esc(t['how_b'])}</b><span>{esc(t['how_b_sub'])}</span></div><ol>{b}</ol></div>
    </div>
  </div>
</section>
"""


def smells(t, lang):
    rail, panels = [], []
    for gid, g in GROUPS.items():
        items = [s for s in SMELLS if s["group"] == gid]
        rail.append('<div class="rail-g" role="presentation"><span class="rail-gh">%s</span>' % esc(g[lang]))
        for s in items:
            first = s["id"] == SMELLS[0]["id"]
            rail.append(
                '<a class="rail-i" role="tab" id="tab-%s" href="#smell-%s" aria-controls="smell-%s" aria-selected="%s" tabindex="%s">%s</a>'
                % (s["id"], s["id"], s["id"], "true" if first else "false", "0" if first else "-1", esc(s["name"])))
        rail.append("</div>")
    for s in SMELLS:
        note = '<p class="sm-note">%s</p>' % esc(s["note"][lang]) if s["note"] else ""
        n_smelly = s["tp"] + s["fn"]
        panels.append(f"""<article class="smell" id="smell-{s['id']}" role="tabpanel" aria-labelledby="tab-{s['id']}">
  <div class="sm-head"><h3>{esc(s['name'])}</h3><span class="sm-grp">{esc(GROUPS[s['group']][lang])}</span></div>
  <p class="sm-desc">{esc(s['desc'][lang])}</p>
  <div class="pair">
    <figure class="ex ex-bad"><figcaption>{esc(t['sm_bad'])}</figcaption><pre><code>{hl(s['bad'])}</code></pre></figure>
    <figure class="ex ex-good"><figcaption>{esc(t['sm_good'])}</figcaption><pre><code>{hl(s['good'])}</code></pre></figure>
  </div>
  {note}
  <dl class="score">
    <div><dt>{esc(t['sm_prec'])}</dt><dd>{num(s['p'], t)}</dd></div>
    <div><dt>{esc(t['sm_rec'])}</dt><dd class="{'dd-warn' if s['fn'] else ''}">{num(s['r'], t)}</dd></div>
    <div><dt>F1</dt><dd>{num(s['f1'], t)}</dd></div>
    <div class="score-note"><dd>{esc(t['sm_oracle'].format(a=n_smelly))}</dd></div>
  </dl>
</article>""")
    return f"""<section class="sec smells" id="smells" aria-labelledby="sm-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="sm-h">{esc(t['sm_h'])}</h2><p class="sec-p">{esc(t['sm_p'])}</p></div>
    <div class="catalog">
      <div class="rail" role="tablist" aria-orientation="vertical" aria-label="{attr(t['sm_h'])}">{''.join(rail)}</div>
      <div class="panels">{''.join(panels)}<p class="src">{esc(t['sm_src'])}</p></div>
    </div>
  </div>
</section>
"""


def install(t):
    dl_unix = "curl -sSL -o install.py " + RAW_INSTALL
    dl_win = "curl.exe -sSL -o install.py " + RAW_INSTALL
    run_unix, run_win = "python3 install.py", "py install.py"
    skip_unix = "python3 install.py --project /path/to/project --ide code,cursor --yes"
    skip_win = "py install.py --project C:\\path\\to\\project --ide code,cursor --yes"
    cli = "java -cp checkstyle-10.23.1-all.jar:arieslinter-1.0.jar \\\n  com.puppycrawl.tools.checkstyle.Main -c checkstyle.xml src/test"
    chips = "".join("<li>%s</li>" % esc(e) for e in EDITORS)

    def os_pair(u, w):
        return ('<div class="os-p" data-os="unix">%s</div><div class="os-p" data-os="win">%s</div>'
                % (codeblock(u, t), codeblock(w, t)))
    return f"""<section class="sec install" id="install" aria-labelledby="in-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="in-h">{esc(t['in_h'])}</h2><p class="sec-p">{esc(t['in_p'])}</p></div>
    <div class="in-grid">
      <div class="in-steps" data-os="unix">
        <div class="os-tabs" role="tablist" aria-label="OS">
          <button type="button" role="tab" id="os-unix" data-os-tab="unix" aria-selected="true" aria-controls="steps">{esc(t['os_unix'])}</button>
          <button type="button" role="tab" id="os-win" data-os-tab="win" aria-selected="false" tabindex="-1" aria-controls="steps">{esc(t['os_win'])}</button>
        </div>
        <ol class="steps" id="steps" role="tabpanel">
          <li><h3>{esc(t['s1'])}</h3>{os_pair(dl_unix, dl_win)}</li>
          <li><h3>{esc(t['s2'])}</h3><p>{esc(t['s2_p'])} <a class="link" href="{BLOB_INSTALL}" rel="noopener">{esc(t['s2_link'])} {ICON_EXT}</a></p></li>
          <li><h3>{esc(t['s3'])}</h3>{os_pair(run_unix, run_win)}
            <p class="step-sub">{esc(t['s3_p'])}</p>{os_pair(skip_unix, skip_win)}</li>
        </ol>
      </div>
      <aside class="in-side">
        <p class="req">{esc(t['req'])}</p>
        <h3>{esc(t['works'])}</h3>
        <ul class="chips">{chips}</ul>
        <p class="muted">{esc(t['works_more'])}</p>
        <details class="cli"><summary>{esc(t['cli'])}</summary>{codeblock(cli, t)}<p class="muted">{esc(t['cli_note'])} {esc(t['cli_more'])} <a class="link" href="{REPO}" rel="noopener">GitHub {ICON_EXT}</a></p></details>
        <p class="honest">{t['in_honest'].format(issues=t['wp'])}</p>
      </aside>
    </div>
  </div>
</section>
"""


def research(t, lang, a):
    pdf = a + CTIC_PDF
    ac_chips = []
    order = ["ar", "ctl", "ci", "da", "et", "eh", "gf", "igt", "mn", "mg", "ra", "rp", "ro", "se", "st", "ut", "vt"]
    ab = dict(ar="AR", ctl="CTL", ci="CI", da="DA", et="ET", eh="EH", gf="GF", igt="IgT", mn="MN", mg="MG", ra="RA", rp="RP", ro="RO", se="SE", st="ST", ut="UT", vt="VT")
    names = {s["id"]: s["name"] for s in SMELLS}
    for i in order:
        warn = i == "mg"
        ac_chips.append('<li class="%s" title="%s: %s"><span>%s</span></li>' % (
            "chip-warn" if warn else "chip-ok", attr(names[i]), esc(t["ac_mg"] if warn else t["ac_ok"]), ab[i]))
    bars = "".join(
        '<li class="bar%s"><div class="bar-t"><span>%s</span><b>%s%%</b></div><div class="bar-b" role="img" aria-label="%s%%"><i style="--v:%s%%"></i></div></li>'
        % (" bar-weak" if k == "A4" else "", esc(txt[lang]), num("%.1f" % v, t), num("%.1f" % v, t), v)
        for v, k, txt in SURVEY)
    return f"""<section class="sec research" id="research" aria-labelledby="re-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="re-h">{esc(t['re_h'])}</h2><p class="sec-p">{esc(t['re_p'])}</p></div>
    <div class="papers">
      <article class="paper">
        <p class="paper-v">{esc(t['p26_v'])}</p>
        <h3>{esc(t['p26_t'])}</h3>
        <p class="paper-a">{esc(t['p26_a'])}</p>
        <p class="paper-d">{esc(t['p26_d'])}</p>
        <p class="paper-l"><a class="link" href="{pdf}">{esc(t['p26_l'][0])}</a><a class="link" href="{ZENODO}" rel="noopener">{esc(t['p26_l'][1])} {ICON_EXT}</a><a class="link" href="{VIDEO}" rel="noopener">{esc(t['p26_l'][2])} {ICON_EXT}</a></p>
      </article>
      <article class="paper">
        <p class="paper-v">{esc(t['p25_v'])}</p>
        <h3>{esc(t['p25_t'])}</h3>
        <p class="paper-a">{esc(t['p25_a'])}</p>
        <p class="paper-d">{esc(t['p25_d'])}</p>
        <p class="paper-l"><a class="link" href="{SBES25_PDF}" rel="noopener">{esc(t['p25_l'][0])} {ICON_EXT}</a><a class="link" href="{SBES25_DOI}" rel="noopener">{esc(t['p25_l'][1])} {ICON_EXT}</a></p>
      </article>
    </div>
    <div class="results">
      <div class="res">
        <h3>{esc(t['ac_h'])}</h3>
        <p>{esc(t['ac_p'])}</p>
        <ul class="dots" aria-label="{attr(t['ac_h'])}">{''.join(ac_chips)}</ul>
        <p class="caveat">{esc(t['ac_cav'])}</p>
      </div>
      <div class="res">
        <h3>{esc(t['dv_h'])}</h3>
        <p>{esc(t['dv_p'])}</p>
        <ul class="bars">{bars}</ul>
        <figure class="quote"><blockquote>{esc(t['dv_quote'])}</blockquote><figcaption>{esc(t['dv_who'])}</figcaption></figure>
        <p class="caveat">{esc(t['dv_cav'])}</p>
      </div>
    </div>
  </div>
</section>
"""


def limits(t):
    items = "".join("<li>%s</li>" % esc(x) for x in t["li"])
    return f"""<section class="sec limits" id="limits" aria-labelledby="li-h">
  <div class="wrap limits-grid">
    <h2 id="li-h">{esc(t['li_h'])}</h2>
    <div><ul class="lim">{items}</ul><a class="link" href="{REPO}" rel="noopener">{esc(t['li_more'])} {ICON_EXT}</a></div>
  </div>
</section>
"""


BIB25 = """@inproceedings{rocha2025arieslinter,
  author    = {Rocha, Rafael and Junior, Eronildo and Virg{\\'i}nio, T{\\'a}ssio and Rocha, Larissa and Bezerra, Carla and Machado, Ivan},
  title     = {AriesLinter: Sniffing Test Smells Before They Happen},
  booktitle = {Anais do XXXIX Simp{\\'o}sio Brasileiro de Engenharia de Software (SBES)},
  year      = {2025},
  pages     = {990--995},
  publisher = {SBC},
  address   = {Porto Alegre, RS, Brasil},
  doi       = {10.5753/sbes.2025.11576}
}"""
BIB26 = """@inproceedings{rocha2026reactive,
  author    = {Rocha, Rafael and Virg{\\'i}nio, Tassio and Machado, Ivan},
  title     = {From Reactive to Preventive: Real-Time Test Smell Avoidance with Linting},
  booktitle = {SBES CTIC, CBSoft 2026},
  year      = {2026},
  address   = {S{\\~a}o Paulo, SP, Brazil},
  note      = {Replication package: https://zenodo.org/records/20945473}
}"""


def team(t):
    return f"""<section class="sec team" id="team" aria-labelledby="tm-h">
  <div class="wrap team-grid">
    <div>
      <h2 id="tm-h">{esc(t['tm_h'])}</h2>
      <p class="person"><b>Rafael Rocha</b><span>{esc(t['tm_role'])}</span><a class="link" href="https://github.com/viRafael" rel="noopener">@viRafael {ICON_EXT}</a></p>
      <p class="sec-p">{t['tm_adv']}</p>
      <p class="muted">{esc(t['tm_inst'])}. <a class="link" href="{LAB}" rel="noopener">{esc(t['tm_lab'])} {ICON_EXT}</a></p>
    </div>
    <div>
      <h3>{esc(t['ci_h'])}</h3>
      <p class="muted">{esc(t['ci_p'])}</p>
      <details class="bib"><summary>SBES CTIC 2026</summary>{codeblock(BIB26, t)}</details>
      <details class="bib"><summary>SBES 2025, Tools Track</summary>{codeblock(BIB25, t)}</details>
    </div>
  </div>
</section>
"""


def close_footer(t, lang):
    links = [REPO, ZENODO, REPO + "/issues"]
    fl = "".join('<a href="%s" rel="noopener">%s</a>' % (u, esc(n)) for u, n in zip(links, t["ft_links"]))
    return f"""<section class="close" aria-labelledby="cl-h">
  <div class="wrap close-in">
    <h2 id="cl-h">{esc(t['cl_h'])}</h2>
    <p>{esc(t['cl_p'])}</p>
    <div class="actions"><a class="btn btn-dark" href="#install">{esc(t['cta_install'])} {ICON_ARROW}</a><a class="btn btn-outline-dark" href="{REPO}" rel="noopener">{ICON_GH} {esc(t['cta_github'])}</a></div>
  </div>
</section>
<footer class="foot">
  <div class="wrap foot-in">
    <a class="brand" href="#top" aria-label="AriesLinter">{LOGO}<span>AriesLinter</span></a>
    <p>{esc(t['ft_license'])} · AriesLab · {esc(t['tm_inst'])}</p>
    <nav class="foot-links" aria-label="Links">{fl}</nav>
  </div>
</footer>
<script src="{'assets/app.js' if lang == 'en' else '../assets/app.js'}?v={ver('app.js')}" defer></script>
</body>
</html>
"""


def page(lang):
    t = T[lang]
    a = "" if lang == "en" else "../"
    return (head(t, lang, a) + nav(t, lang, a) + '<main id="main">\n' + hero(t) + how(t)
            + smells(t, lang) + install(t) + research(t, lang, a) + limits(t) + team(t) + "</main>\n"
            + close_footer(t, lang))


def main():
    os.makedirs(os.path.join(OUT, "pt"), exist_ok=True)
    for lang, path in (("en", "index.html"), ("pt", os.path.join("pt", "index.html"))):
        with open(os.path.join(OUT, path), "w", encoding="utf-8") as f:
            f.write(page(lang))
        print("wrote", os.path.join("docs", path))


if __name__ == "__main__":
    main()
