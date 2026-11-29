# -*- coding: utf-8 -*-
"""Content for the AriesLinter site. Every claim here comes from the README,
the SBES 2025 record, or the SBES CTIC 2026 paper (see PRODUCT.md)."""

REPO = "https://github.com/viRafael/arieslinter"
RAW_INSTALL = "https://raw.githubusercontent.com/viRafael/arieslinter/main/install.py"
BLOB_INSTALL = REPO + "/blob/main/install.py"
ZENODO = "https://zenodo.org/records/20945473"
VIDEO = "https://doi.org/10.5281/zenodo.15484942"
SBES25_DOI = "https://doi.org/10.5753/sbes.2025.11576"
SBES25_PDF = "https://sol.sbc.org.br/index.php/sbes/article/view/37089/36874"
CTIC_PDF = "assets/papers/from-reactive-to-preventive-ctic-2026.pdf"
LAB = "https://arieslab.github.io/arieslab/"
SITE = "https://virafael.github.io/arieslinter/"

EDITORS = ["VS Code", "VS Code Insiders", "VSCodium", "Cursor", "Windsurf",
           "Antigravity", "IntelliJ IDEA"]

# group ids -> names
GROUPS = {
    "assert": {"en": "Assertions", "pt": "Asserções"},
    "struct": {"en": "Test structure", "pt": "Estrutura do teste"},
    "fixture": {"en": "Fixture and setup", "pt": "Fixture e preparação"},
    "world": {"en": "Resources and time", "pt": "Recursos e tempo"},
}

# id, name, group, p, r, tp, fn, fp, tn, desc{en,pt}, bad, good, note{en,pt}|None
SMELLS = [
    dict(id="ar", name="Assertion Roulette", group="assert", tp=10, fn=0,
         desc=dict(
             en="Several assertions in one test with no failure message. When the test fails, you cannot tell which assertion broke.",
             pt="Várias asserções no mesmo teste sem mensagem de falha. Quando o teste quebra, não dá para saber qual asserção falhou."),
         bad='assertEquals("PAID", order.status());\nassertTrue(order.isShipped());\nassertNotNull(order.id());',
         good='assertEquals("PAID", order.status(), "order status");\nassertTrue(order.isShipped(), "order shipped");\nassertNotNull(order.id(), "order id");',
         note=dict(
             en="Known limit: a message that is not a literal (a variable, a method call) is counted as missing.",
             pt="Limite conhecido: uma mensagem que não é literal (variável, chamada de método) é contada como ausente.")),
    dict(id="da", name="Duplicate Assert", group="assert", tp=10, fn=0,
         desc=dict(
             en="The same assertion, with the same parameters, repeated inside one test.",
             pt="A mesma asserção, com os mesmos parâmetros, repetida dentro de um teste."),
         bad='assertEquals("ana", user.name(), "name");\nassertEquals("ana", user.name(), "name");',
         good='assertEquals("ana", user.name(), "name");\nassertEquals("ana@mail.test", user.email(), "email");',
         note=None),
    dict(id="mn", name="Magic Number", group="assert", tp=10, fn=0,
         desc=dict(
             en="A numeric literal in an assertion that says nothing about why that number is expected.",
             pt="Um literal numérico dentro de uma asserção que não diz por que aquele número é o esperado."),
         bad='assertEquals(86400, session.ttlSeconds(), "ttl");',
         good='private static final int ONE_DAY_SECONDS = 86400;\n\nassertEquals(ONE_DAY_SECONDS, session.ttlSeconds(), "ttl");',
         note=dict(
             en="Known limit: it also flags 0 and 1, which are often fine.",
             pt="Limite conhecido: também sinaliza 0 e 1, que muitas vezes estão corretos.")),
    dict(id="ra", name="Redundant Assertion", group="assert", tp=10, fn=0,
         desc=dict(
             en="An assertion that always passes or always fails, such as comparing identical values.",
             pt="Uma asserção que sempre passa ou sempre falha, como comparar valores idênticos."),
         bad='assertTrue(true);\nassertEquals(user, user);',
         good='assertTrue(result.isOk(), "login result");',
         note=None),
    dict(id="se", name="Sensitive Equality", group="assert", tp=10, fn=0,
         desc=dict(
             en="Comparing objects through toString(). Any change to the text representation breaks the test.",
             pt="Comparar objetos por meio de toString(). Qualquer mudança na representação em texto quebra o teste."),
         bad='assertEquals("User{name=ana}", user.toString(), "user");',
         good='assertEquals(expectedUser, user, "user");',
         note=None),
    dict(id="ut", name="Unknown Test", group="assert", tp=10, fn=0,
         desc=dict(
             en="A test with no assertion. JUnit marks it as passed whatever happens.",
             pt="Um teste sem nenhuma asserção. O JUnit o marca como aprovado aconteça o que acontecer."),
         bad='@Test\nvoid syncsAccounts() {\n    service.sync();\n}',
         good='@Test\nvoid syncsAccounts() {\n    service.sync();\n    assertTrue(service.isInSync(), "in sync");\n}',
         note=None),

    dict(id="ctl", name="Conditional Test Logic", group="struct", tp=10, fn=0,
         desc=dict(
             en="if, switch, for or while inside a test. A test should run straight through, with no branches.",
             pt="if, switch, for ou while dentro de um teste. Um teste deve rodar em linha reta, sem ramificações."),
         bad='for (Item item : cart.items()) {\n    if (item.isTaxable()) {\n        assertTrue(item.hasTax(), "tax");\n    }\n}',
         good='@Test\nvoid taxableItemHasTax() {\n    assertTrue(taxableItem.hasTax(), "tax");\n}',
         note=None),
    dict(id="eh", name="Exception Handling", group="struct", tp=10, fn=0,
         desc=dict(
             en="try, catch or throw inside a test, so pass or fail depends on an exception instead of the framework.",
             pt="try, catch ou throw dentro de um teste, de modo que passar ou falhar depende de uma exceção e não do framework."),
         bad='try {\n    parser.parse("x");\n    fail("expected an error");\n} catch (ParseException e) {\n}',
         good='assertThrows(ParseException.class, () -> parser.parse("x"));',
         note=None),
    dict(id="et", name="Empty Test", group="struct", tp=10, fn=0,
         desc=dict(
             en="A test method with no executable statements. It passes and proves nothing.",
             pt="Um método de teste sem nenhum comando executável. Ele passa e não prova nada."),
         bad='@Test\nvoid refundsOrder() {\n}',
         good='@Test\nvoid refundsOrder() {\n    order.refund();\n    assertTrue(order.isRefunded(), "refunded");\n}',
         note=None),
    dict(id="igt", name="Ignored Test", group="struct", tp=10, fn=0,
         desc=dict(
             en="A test switched off with @Ignore. It stays in the suite and never runs.",
             pt="Um teste desligado com @Ignore. Ele continua na suíte e nunca roda."),
         bad='@Ignore\n@Test\nvoid legacyCheckout() {\n    // ...\n}',
         good='// Fix the test, or delete it.\n@Test\nvoid legacyCheckout() {\n    // ...\n}',
         note=dict(
             en="Known limit: only JUnit 4 @Ignore is detected. JUnit 5 @Disabled is not.",
             pt="Limite conhecido: só o @Ignore do JUnit 4 é detectado. O @Disabled do JUnit 5 não é.")),
    dict(id="vt", name="Verbose Test", group="struct", tp=10, fn=0,
         desc=dict(
             en="A test method longer than 30 lines. Long tests are hard to read and hide what they check.",
             pt="Um método de teste com mais de 30 linhas. Testes longos são difíceis de ler e escondem o que verificam."),
         bad='@Test\nvoid checkout() {\n    // 30+ lines of setup,\n    // actions and checks\n    // all in one method\n}',
         good='@Test\nvoid checkout() {\n    Cart cart = cartWithTwoBooks();\n    Receipt receipt = pay(cart);\n    assertPaid(receipt);\n}',
         note=dict(
             en="Known limit: the 30-line threshold is fixed and cannot be configured.",
             pt="Limite conhecido: o limite de 30 linhas é fixo e não pode ser configurado.")),
    dict(id="rp", name="Redundant Print", group="struct", tp=6, fn=0,
         desc=dict(
             en="Leftover print statements in a test. They clutter the console and check nothing.",
             pt="Comandos de impressão esquecidos num teste. Poluem o console e não verificam nada."),
         bad='System.out.println("result = " + result);\nassertTrue(result.isOk(), "result");',
         good='assertTrue(result.isOk(), "result");',
         note=None),

    dict(id="ci", name="Constructor Initialization", group="fixture", tp=10, fn=0,
         desc=dict(
             en="A test class with a constructor. Set fields up in a setUp method instead.",
             pt="Uma classe de teste com construtor. Prepare os campos em um método setUp."),
         bad='class CartTest {\n    private Cart cart;\n\n    CartTest() {\n        cart = new Cart();\n    }\n}',
         good='class CartTest {\n    private Cart cart;\n\n    @BeforeEach\n    void setUp() {\n        cart = new Cart();\n    }\n}',
         note=None),
    dict(id="gf", name="General Fixture", group="fixture", tp=10, fn=0,
         desc=dict(
             en="setUp creates fields that some tests never use. The shared fixture is too general.",
             pt="O setUp cria campos que alguns testes nunca usam. A fixture compartilhada é geral demais."),
         bad='@BeforeEach\nvoid setUp() {\n    db = new FakeDb();\n    mailer = new FakeMailer(); // 1 of 4 tests\n}',
         good='@BeforeEach\nvoid setUp() {\n    db = new FakeDb();\n}\n\n@Test\nvoid sendsReceipt() {\n    mailer = new FakeMailer();\n    // ...\n}',
         note=None),

    dict(id="mg", name="Mystery Guest", group="world", tp=9, fn=1,
         desc=dict(
             en="A test that depends on an external resource, such as a file, a database or the network, that the test itself does not show.",
             pt="Um teste que depende de um recurso externo, como arquivo, banco de dados ou rede, que o próprio teste não mostra."),
         bad='File users = new File("data/users.csv");\nList<User> list = loader.load(users);',
         good='List<User> list = loader.parse("ana,ana@mail.test");',
         note=dict(
             en="The one miss in the evaluation: one Mystery Guest instance was not detected (recall 0.90). It also flags @TempDir.",
             pt="O único erro da avaliação: uma instância de Mystery Guest não foi detectada (recall 0,90). Também sinaliza @TempDir.")),
    dict(id="ro", name="Resource Optimism", group="world", tp=10, fn=0,
         desc=dict(
             en="Using a file or external resource without first checking that it exists.",
             pt="Usar um arquivo ou recurso externo sem antes verificar se ele existe."),
         bad='File config = new File("app.properties");\nsettings.load(config);',
         good='File config = new File("app.properties");\nassumeTrue(config.exists(), "config present");\nsettings.load(config);',
         note=None),
    dict(id="st", name="Sleepy Test", group="world", tp=10, fn=0,
         desc=dict(
             en="Thread.sleep() inside a test. It slows the suite and makes the result depend on timing.",
             pt="Thread.sleep() dentro de um teste. Deixa a suíte lenta e faz o resultado depender do tempo."),
         bad='Thread.sleep(2000);\nassertTrue(queue.isEmpty(), "drained");',
         good='await().until(queue::isEmpty);',
         note=None),
]
for s in SMELLS:
    s["fp"] = 0
    s["tn"] = 10
    s["p"] = "1.00"
    s["r"] = "1.00" if s["fn"] == 0 else "0.90"
    s["f1"] = "1.00" if s["fn"] == 0 else "0.95"

# survey (paper, section 5.2): % of 17 participants
SURVEY = [
    # key, value, en, pt
    (94.1, "A5", dict(en="Found real-time detection useful or very useful", pt="Acharam a detecção em tempo real útil ou muito útil")),
    (88.2, "A9", dict(en="Prefer real-time over detection after the code is written", pt="Preferem tempo real à detecção feita depois de o código estar escrito")),
    (88.2, "A10", dict(en="Would use it in their regular workflow", pt="Usariam no fluxo de trabalho do dia a dia")),
    (94.1, "A7", dict(en="Said immediate feedback would encourage them to refactor as they write (definitely or probably)", pt="Disseram que o feedback imediato os incentivaria a refatorar enquanto escrevem (com certeza ou provavelmente)")),
    (35.3, "A4", dict(en="Rated installation easy or very easy", pt="Acharam a instalação fácil ou muito fácil")),
]
