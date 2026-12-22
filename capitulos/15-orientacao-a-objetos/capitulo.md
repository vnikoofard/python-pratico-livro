---
title: "15. Programação orientada a objetos"
numbering:
  enumerator: "15.%s"
---

Os programas deste livro até aqui foram feitos de duas coisas separadas: **dados** (números, textos, listas, dicionários, arrays) e **funções** que recebem esses dados e devolvem resultados. A agenda telefônica do Capítulo 8, por exemplo, era um dicionário guardado num arquivo JSON e um punhado de funções (`inserir`, `buscar`) que abriam o arquivo a cada operação. Os aplicativos com Tkinter guardavam os *widgets* em variáveis soltas, que as funções de *callback* precisavam enxergar. Isso funciona bem enquanto o programa é pequeno. Quando ele cresce, fica difícil saber que funções mexem em que dados.

A **programação orientada a objetos** junta as duas coisas: um **objeto** guarda os seus dados (os **atributos**) e sabe fazer coisas com eles (os **métodos**). Você já usou objetos em quase todos os capítulos sem escrever nenhum: um texto sabe se converter em minúsculas (`texto.lower()`), uma lista sabe crescer (`lista.append(x)`), um array do NumPy sabe a sua forma (`a.shape`), uma janela do Tkinter sabe mudar o título (`janela.title(...)`). Neste capítulo você vai escrever os seus próprios tipos de objeto, as **classes**, com um exemplo propositalmente simples: um ser humano bem simplificado que dorme, acorda e faz aniversário, e um estudante da faculdade que herda tudo isso e acrescenta o curso e o período.

No fim do capítulo, a mesma ideia reorganiza dois projetos anteriores: a agenda telefônica vira uma classe `Agenda`, e o conversor de temperatura do Capítulo 5 vira uma classe que **é** uma janela do Tkinter. O Capítulo 16 usa uma classe para o tabuleiro do Jogo da Vida.

:::{important} Neste capítulo você vai aprender a:
1. reconhecer objetos, atributos e métodos no código que você já escreveu;
2. definir uma classe com `class`, o método `__init__` e o parâmetro `self`, e criar objetos a partir dela;
3. escrever métodos que mudam o estado do objeto ou devolvem valores, e o método especial `__str__`;
4. criar uma classe-filha por herança, usar `super()`, substituir métodos e recusar objetos inválidos com `raise`;
5. guardar classes num módulo e reorganizar um programa (a agenda, um aplicativo Tkinter) como classe.
:::
(sec-c15-1)=
## 15.1 Objetos você já usa

Todo valor em Python é um **objeto**, e todo objeto tem um **tipo**, que o Python chama de **classe**. A função `type`, do Capítulo 1, mostra a classe:

```python
import numpy as np

texto = "Olá, Mundo"
a = np.array([[1, 2, 3], [4, 5, 6]])
print(type(texto), type(a))
print(texto.lower(), a.shape, a.sum())
```

```text
<class 'str'> <class 'numpy.ndarray'>
olá, mundo (2, 3) 21
```

O ponto depois do nome do objeto dá acesso ao que está **dentro** dele. Há duas espécies de coisas lá dentro. Os **métodos** são funções que pertencem ao objeto e se chamam com parênteses: `texto.lower()` devolve uma cópia do texto em minúsculas, `a.sum()` soma os elementos do array. Os **atributos** são valores guardados no objeto e se leem sem parênteses: `a.shape` é a forma do array (Capítulo 11).

A **classe** é a receita, e os **objetos** (também chamados **instâncias**) são as coisas feitas com a receita. Há uma só classe `str` e milhões de textos, cada um com o seu conteúdo; todos sabem fazer `lower()`. Quando você escreveu `janela = tk.Tk()` no Capítulo 1, criou um objeto da classe `Tk`; `tk.Button(janela, text="OK")` cria um objeto da classe `Button`. Escrever uma classe é inventar um tipo novo, com os atributos e os métodos que o seu problema pede.

(sec-c15-2)=
## 15.2 A primeira classe

Comecemos por um ser humano, bem simplificado, que tem um nome e uma naturalidade (a cidade onde nasceu), e que sabe dormir, acordar e se descrever.

```python
class Humano:
    """Um ser humano, bem simplificado."""

    def __init__(self, nome, naturalidade):
        self.nome = nome
        self.naturalidade = naturalidade

    def dormir(self):
        self.status = "dormindo"
        print(f"{self.nome} está {self.status}")

    def acordar(self):
        self.status = "acordado"
        print(f"{self.nome} está {self.status}")

    def descrever(self):
        print(f"{self.nome}, natural de {self.naturalidade}, está {self.status}.")
```

Esse bloco não imprime nada: ele só **define** a classe, como um `def` só define uma função. Para usá-la, criamos um objeto chamando a classe como se fosse uma função:

```python
sophia = Humano("Sophia", "Resende")
heitor = Humano("Heitor", "Niterói")
sophia.dormir()
heitor.acordar()
sophia.descrever()
heitor.descrever()
print(sophia.nome, heitor.nome)
```

```text
Sophia está dormindo
Heitor está acordado
Sophia, natural de Resende, está dormindo.
Heitor, natural de Niterói, está acordado.
Sophia Heitor
```

Vamos ler a classe por partes.

* **`class Humano:`** abre a definição; tudo o que está indentado embaixo pertence à classe. Por convenção, nomes de classes começam com maiúscula e juntam as palavras sem sublinhado (`Humano`, `JogoDaVida`), para distingui-los dos nomes de funções e variáveis (`contar_vizinhos`, `numero_secreto`).
* **A *docstring*** descreve a classe, como nas funções do Capítulo 3; `help(Humano)` a mostra.
* **Os métodos** são funções definidas com `def` **dentro** da classe, chamadas com o ponto: `sophia.dormir()`.
* **`__init__`** (dois sublinhados de cada lado) é um método especial: o Python o chama sozinho quando o objeto é criado, e os argumentos de `Humano("Sophia", "Resende")` vão para os seus parâmetros `nome` e `naturalidade`. O nome vem de *initialize*; outras linguagens chamam esse método de **construtor**.
* **`self.nome = nome`** guarda o valor do parâmetro `nome` num **atributo** do objeto. O parâmetro desaparece quando o `__init__` termina, como toda variável local (Capítulo 3); o atributo fica guardado no objeto enquanto ele existir.

(sec-c15-2-1)=
### 15.2.1 O que é `self`

Todo método recebe, como **primeiro** parâmetro, o próprio objeto sobre o qual ele age. Por convenção, esse parâmetro se chama `self` ("si mesmo"). Quando você escreve `sophia.dormir()`, o Python procura o método `dormir` na classe de `sophia` e o chama com `sophia` no lugar de `self`; escrever `Humano.dormir(sophia)` dá exatamente o mesmo resultado. Dentro do método, `self.status = "dormindo"` quer dizer "o atributo `status` **deste** objeto". É assim que o mesmo código serve para muitos objetos, cada um com os seus valores: o `heitor.acordar()` acima não mexeu no `status` da Sophia. A Figura [%s](#fig-c15-1) resume a ideia: uma classe, vários objetos, cada um com os seus próprios atributos e todos com os mesmos métodos.

:::{figure} figuras/fig01_classe_objetos.png
:label: fig-c15-1
:width: 85%

A classe `Humano` descreve que atributos e que métodos todo humano tem. Cada chamada `Humano(...)` cria um objeto novo, com os seus próprios valores dos atributos (ilustrativo).
:::

:::{warning} Erro comum: esquecer o `self`
Se uma classe `Gato` define o método `dormir` sem o parâmetro (`def dormir():`), a chamada `Gato().dormir()` termina com

```text
TypeError: Gato.dormir() takes 0 positional arguments but 1 was given
```

A mensagem parece absurda (você não passou argumento nenhum), mas faz sentido: `objeto.dormir()` vira `Gato.dormir(objeto)`, e o objeto é o argumento que sobra. **Correção:** todo método começa com `self`: `def dormir(self):`. O erro irmão é esquecer o `self.` dentro do método: `status = "dormindo"` cria uma variável local, que some no fim do método, em vez de mudar o atributo do objeto.
:::

(sec-c15-3)=
## 15.3 Atributos: o estado do objeto

Os valores dos atributos de um objeto num dado momento formam o seu **estado**. A primeira versão da classe tem um defeito: o atributo `status` só passa a existir quando `dormir` ou `acordar` é chamado.

:::{warning} Erro comum: um atributo criado fora do `__init__`
Com a primeira versão da classe, um humano recém-criado que tenta se descrever, `Humano("Yasmin", "Juiz de Fora").descrever()`, provoca

```text
AttributeError: 'Humano' object has no attribute 'status'
```

O objeto ainda não tem aquele atributo: ele seria criado num método que ainda não foi chamado. O mesmo erro aparece quando o nome está escrito errado (`self.stauts`). **Correção:** crie **todos** os atributos no `__init__`, nem que seja com um valor provisório (`0`, `""`, `None`, uma lista vazia). Lendo só o `__init__`, qualquer pessoa fica sabendo tudo o que um objeto da classe guarda.
:::

A segunda versão da classe cria o `status` no `__init__`, acrescenta a idade, que começa em zero, e um método que a aumenta. Os métodos `dormir`, `acordar` e `descrever` não mudam; o que muda é:

```python
    def __init__(self, nome, naturalidade):
        self.nome = nome
        self.naturalidade = naturalidade
        self.status = "acordado"
        self.idade = 0

    def aniversario(self):
        self.idade += 1
        print(f"{self.nome} fez aniversário e agora tem {self.idade} ano(s)")
```

A partir daqui, a classe cresce método a método e, para não repeti-la inteira a cada passo, mostramos só o que muda. A versão completa está no arquivo `programas/uerj.py`, e a [Seção 15.8](#sec-c15-8) mostra como usá-la. Ao redefinir uma classe, os objetos criados com a versão antiga continuam sendo da versão antiga: é preciso criá-los de novo.

```python
yasmin = Humano("Yasmin", "Juiz de Fora")
yasmin.descrever()
yasmin.aniversario()
yasmin.idade = 20
yasmin.aniversario()
```

```text
Yasmin, natural de Juiz de Fora, está acordado.
Yasmin fez aniversário e agora tem 1 ano(s)
Yasmin fez aniversário e agora tem 21 ano(s)
```

Há duas maneiras de mudar um atributo: por um método, como `aniversario()`, ou diretamente, com uma atribuição (`yasmin.idade = 20`). A segunda é permitida, mas nada impede alguém de escrever `yasmin.idade = -5`. Outras linguagens têm atributos "privados", que só os métodos da classe podem mudar. O Python tem uma **convenção**: um nome que começa com sublinhado (`self._idade`) avisa que o atributo é assunto interno da classe, para ser lido e mudado só pelos métodos. O Python não impede o acesso; o sublinhado é um aviso entre programadores.

(sec-c15-4)=
## 15.4 Métodos que devolvem valores

Vamos dar ao humano um método que sorteia se ele está feliz, com probabilidade de 90%. Com o módulo `random` do Capítulo 2, o método fica assim (dentro da classe, com `import random` no início do arquivo):

```python
    def esta_feliz(self):
        """Devolve True com probabilidade 0,9."""
        return random.random() < 0.9
```

`random.random()` sorteia um número entre 0 e 1, que fica abaixo de 0,9 em 90% das vezes. O método não imprime nada: ele **devolve** `True` ou `False`. É a separação entre lógica e interface do Capítulo 5: um método que devolve um valor pode entrar em contas e ser testado com `assert`; um que só imprime, não. Quantos dias de um ano o Heitor passa feliz?

```python
import random

random.seed(1)
heitor = Humano("Heitor", "Niterói")
dias_felizes = 0
for dia in range(365):
    if heitor.esta_feliz():
        dias_felizes += 1
print(dias_felizes)
```

```text
327
```

O esperado é $0{,}9 \times 365 \approx 328{,}5$; o sorteio dá um pouco mais ou um pouco menos a cada ano.

(sec-c15-5)=
## 15.5 Métodos especiais: `__str__`

O que acontece se você imprimir um humano? `print(heitor)` mostra algo como `<__main__.Humano object at 0x7cc7d4b1c290>`. O Python não sabe como mostrar um objeto de uma classe que ele não conhece, e escreve onde a classe foi definida (`__main__` é o programa ou caderno que está rodando), o nome da classe e o endereço do objeto na memória (que muda a cada execução). Para escolher o texto, a classe define o método especial `__str__`, que deve **devolver** um texto:

```python
    def __str__(self):
        return f"{self.nome}, {self.idade} ano(s), {self.status}"
```

Com ele, `print` e as *f-strings* passam a usar o texto escolhido:

```python
heitor = Humano("Heitor", "Niterói")
heitor.aniversario()
heitor.dormir()
print(heitor)
print(f"Notícia: {heitor}")
```

```text
Heitor fez aniversário e agora tem 1 ano(s)
Heitor está dormindo
Heitor, 1 ano(s), dormindo
Notícia: Heitor, 1 ano(s), dormindo
```

Os métodos com dois sublinhados de cada lado são os **métodos especiais** (em inglês, *dunder methods*, de *double underscore*). Você não os chama diretamente: o Python os chama quando o objeto aparece numa operação da linguagem. `__init__` é chamado por `Classe(...)`; `__str__`, por `print(obj)`, `str(obj)` e `f"{obj}"`; `__len__`, por `len(obj)`; `__eq__`, por `obj == outro`; `__add__`, por `obj + outro`. É por causa deles que o mesmo `+` soma números, junta textos e soma arrays elemento a elemento: cada classe define o seu `__add__`.

(sec-c15-6)=
## 15.6 Herança: o estudante é um humano

Um estudante da Faculdade de Tecnologia tem tudo o que um humano tem e mais algumas coisas: um curso e um ano de ingresso. Em vez de copiar a classe `Humano` e acrescentar o que falta, criamos uma classe-filha que **herda** dela:

```python
class Uerjiano(Humano):
    def __init__(self, nome, naturalidade, curso, ano_ingresso):
        super().__init__(nome, naturalidade)
        self.curso = curso
        self.ano_ingresso = ano_ingresso

    def periodo(self, ano_atual):
        """Número de semestres desde o ingresso (dois por ano)."""
        return 2 * (ano_atual - self.ano_ingresso)
```

O nome entre parênteses em `class Uerjiano(Humano)` diz que `Uerjiano` é uma **classe-filha** (ou subclasse) de `Humano`, a **classe-mãe** (ou superclasse). Um objeto `Uerjiano` tem todos os métodos de `Humano` sem que eles sejam escritos de novo:

```python
gustavo = Uerjiano("Gustavo", "Volta Redonda", "mecânica", 2023)
gustavo.aniversario()
print(gustavo.curso, gustavo.periodo(2026))
print(isinstance(gustavo, Uerjiano), isinstance(gustavo, Humano))
```

```text
Gustavo fez aniversário e agora tem 1 ano(s)
mecânica 6
True True
```

A função `isinstance` confirma a relação: o Gustavo é um `Uerjiano` e **também é** um `Humano`. A herança serve para a relação "é um": todo estudante é um humano, mas nem todo humano é estudante.

A linha mais importante da classe-filha é `super().__init__(nome, naturalidade)`. O `__init__` de `Uerjiano` **substitui** o de `Humano`; se ele não chamasse o da mãe, os atributos `nome`, `naturalidade`, `status` e `idade` nunca seriam criados. `super()` dá acesso aos métodos da classe-mãe, e a chamada deixa a mãe fazer a parte dela antes de a filha acrescentar a sua. Como o novo `__init__` pede quatro argumentos, `Uerjiano("Gustavo", "Volta Redonda")` dá `TypeError: Uerjiano.__init__() missing 2 required positional arguments: 'curso' and 'ano_ingresso'`.

(sec-c15-6-1)=
### 15.6.1 Substituir um método

Uma classe-filha também pode **substituir** (em inglês, *override*) um método da mãe, escrevendo outro com o mesmo nome. Digamos que o estudante seja bem menos feliz que o humano comum: 20% dos dias, em vez de 90%. E a descrição de um estudante deve mencionar o curso. Dentro de `Uerjiano`:

```python
    def esta_feliz(self):
        """Devolve True com probabilidade 0,2 (substitui o método de Humano)."""
        return random.random() < 0.2

    def __str__(self):
        return f"{super().__str__()}, aluno(a) de {self.curso}"
```

Quando você chama `evellyn.esta_feliz()`, o Python procura o método primeiro na classe do objeto (`Uerjiano`); só se não achar, procura na mãe (`Humano`). O `__str__` da filha mostra o outro uso de `super()`: aproveitar o método da mãe e completar o resultado. Com a versão completa do módulo:

```python
from uerj import Uerjiano, contar_dias_felizes

random.seed(2)
evellyn = Uerjiano("Evellyn", "Resende", "química", 2018)
print(evellyn)
print(contar_dias_felizes(evellyn), "dias felizes em 365")
```

```text
Evellyn, 0 ano(s), acordado, aluno(a) de química
74 dias felizes em 365
```

A função `contar_dias_felizes(pessoa)` é o laço da [Seção 15.4](#sec-c15-4) guardado numa função. Ela funciona com qualquer objeto que tenha um método `esta_feliz`, seja um `Humano` ou um `Uerjiano`: não precisa saber a classe do objeto, só que ele responde àquele método. A Figura [%s](#fig-c15-3) repete o ano 2000 vezes para cada classe: a mesma chamada, `pessoa.esta_feliz()`, dá resultados diferentes conforme a classe do objeto.

:::{figure} figuras/fig03_dias_felizes.png
:label: fig-c15-3
:width: 85%

Número de dias felizes em 365, em 2000 anos simulados, para um `Humano` (probabilidade 0,9 por dia) e para um `Uerjiano` (0,2 por dia, porque a classe-filha substitui o método `esta_feliz`). As linhas tracejadas marcam os valores esperados, $0{,}9 \times 365$ e $0{,}2 \times 365$ (simulação).
:::

:::{warning} Erro comum: um atributo com o nome de um método
Uma primeira versão do método `periodo` poderia guardar o resultado num atributo com o mesmo nome:

```python
class Calouro(Humano):
    def periodo(self):
        self.periodo = 2 * (2026 - 2024)
        return self.periodo
```

Com `ana = Calouro("Ana", "Resende")`, a primeira chamada `ana.periodo()` devolve 4; a segunda termina com `TypeError: 'int' object is not callable`. A primeira chamada funciona e, no caminho, cria o atributo `ana.periodo`, que esconde o método da classe. Na segunda, `ana.periodo` já é o inteiro 4, e "chamar" um inteiro com parênteses não tem sentido. **Correção:** nunca use o mesmo nome para um atributo e um método. Aqui nem é preciso guardar o valor: basta devolvê-lo, como em `Uerjiano.periodo`.
:::

(sec-c15-7)=
## 15.7 Recusar um objeto inválido

A Faculdade de Tecnologia tem os cursos de engenharia mecânica, de produção e química, e nenhum outro. Um estudante de um curso que não existe não deveria poder ser criado. O `__init__` é o lugar de conferir:

```python
    CURSOS = ("mecânica", "produção", "química")

    def __init__(self, nome, naturalidade, curso, ano_ingresso):
        super().__init__(nome, naturalidade)
        if curso.lower() not in self.CURSOS:
            raise ValueError(f"Não há o curso {curso} na FAT")
        self.curso = curso
        self.ano_ingresso = ano_ingresso
```

Duas novidades. **`CURSOS`** é um **atributo de classe**: fica no corpo da classe, fora dos métodos, e é o mesmo para todos os objetos (`Uerjiano.CURSOS`, ou `self.CURSOS` de dentro de um método). Os atributos criados com `self.` no `__init__` são **atributos de instância**: cada objeto tem os seus. O nome em maiúsculas segue a convenção para valores que não mudam, como `ZERO_ABSOLUTO_F` no Capítulo 5.

**`raise ValueError(...)`** levanta um erro de propósito. Você viu o Python levantar `ValueError` sozinho quando `float("abc")` não consegue converter o texto (Capítulo 5); aqui é o nosso código que decide que o valor é inválido:

```python
renan = Uerjiano("Renan", "Barra Mansa", "Física", 2024)
```

```text
Traceback (most recent call last):
  ...
ValueError: Não há o curso Física na FAT
```

O objeto não chega a existir: o erro interrompe o `__init__`, a atribuição `renan = ...` não acontece, e um `print(renan)` logo depois dá `NameError: name 'renan' is not defined`. É melhor assim do que criar um estudante inválido e descobrir o problema muito depois, longe do lugar onde ele nasceu. Quem cria o objeto pode tratar o erro com `try`/`except`, como no Capítulo 5 (`except ValueError as erro:` e, dentro, `print("Matrícula recusada:", erro)`).

(sec-c15-8)=
## 15.8 Um objeto dentro do outro, e classes em módulos

Um atributo pode guardar qualquer objeto, inclusive um de outra classe que você escreveu. Cada estudante tem uma moradia: uma classe `Moradia`, com um atributo `tipo` (que vale `"república"` se nada for dito na criação) e um método `descrever()`, que imprime `Mora em:` e o tipo. O `__init__` de `Uerjiano` ganha a linha `self.moradia = Moradia()`. Os pontos se encadeiam: `pedro.moradia` é um objeto `Moradia`, e `pedro.moradia.descrever()` chama um método dele.

```python
from uerj import Uerjiano

pedro = Uerjiano("Pedro", "Resende", "Mecânica", 2022)
pedro.moradia.descrever()
pedro.moradia.tipo = "apartamento"
pedro.moradia.descrever()
```

```text
Mora em: república
Mora em: apartamento
```

Isso se chama **composição**, e serve para a relação "tem um": o estudante não **é** uma moradia, ele **tem** uma. A Figura [%s](#fig-c15-2) mostra as três classes e as duas relações. Regra prática: use herança quando a frase "um X é um Y" for verdadeira, e composição quando a verdadeira for "um X tem um Y". Na dúvida, prefira a composição, que deixa as classes mais independentes.

:::{figure} figuras/fig02_heranca.png
:label: fig-c15-2
:width: 85%

As classes do capítulo. `Uerjiano` herda de `Humano` (um estudante **é um** humano): recebe todos os atributos e métodos da mãe, acrescenta outros (+) e substitui alguns (\*). Cada `Uerjiano` **tem uma** `Moradia`, guardada no atributo `moradia` (ilustrativo).
:::

Uma classe útil vai ser usada em vários programas. Em vez de copiá-la, guarde-a num arquivo `.py` e importe-a, como você importa o `random`. As três classes do capítulo estão em `programas/uerj.py`, e um programa ou caderno aberto na mesma pasta as usa com `from uerj import Humano, Uerjiano`, como nos blocos acima. As outras formas de importar também valem: `import uerj as ue` (as classes viram `ue.Humano` e `ue.Uerjiano`) e `from uerj import *`, que traz tudo o que o módulo define. Evite a última: ela despeja no seu programa nomes que você não vê, e um deles pode esconder uma variável sua. No Jupyter, depois de editar o módulo, reinicie o kernel (menu *Kernel*, *Restart*): o Python importa cada módulo uma só vez por sessão, e um novo `import` não traz a versão nova. O fim de `uerj.py` tem um bloco `if __name__ == "__main__":`, como o conversor do Capítulo 5: o que está dentro dele (os testes da classe) roda quando você executa `python uerj.py` no terminal, e não roda quando o arquivo é importado.

(sec-c15-9)=
## 15.9 A agenda telefônica como classe

No Capítulo 8, a agenda era um dicionário num arquivo JSON e funções que abriam esse arquivo a cada operação. Como classe, o caminho do arquivo e o dicionário de contatos viram atributos, e cada operação vira um método. O arquivo é lido uma só vez, quando a agenda é criada. Trecho de `programas/agenda.py`:

```python
import json
from pathlib import Path


class Agenda:
    def __init__(self, caminho):
        self.caminho = Path(caminho)
        if self.caminho.exists():
            with open(self.caminho, encoding="utf-8") as arquivo:
                self.contatos = json.load(arquivo)
        else:
            self.contatos = {}

    def inserir(self, nome, numero):
        self.contatos[nome.lower()] = numero
        self.salvar()

    def buscar(self, nome):                 # devolve None se não achar
        return self.contatos.get(nome.lower())
```

O método `salvar` grava `self.contatos` no arquivo com `json.dump`, e o método especial `__len__` devolve `len(self.contatos)`. A classe não tem nenhum `input` nem `print`: ela guarda, busca e grava. Por isso pode ser usada e testada sem ninguém digitando nada:

```python
Path("saidas").mkdir(exist_ok=True)
caminho = Path("saidas") / "agenda_teste.json"
caminho.unlink(missing_ok=True)          # começa do zero

agenda = Agenda(caminho)
agenda.inserir("Sophia", "21 99999-0001")
agenda.inserir("Heitor", "24 98888-0002")
outra = Agenda(caminho)                  # relê o arquivo gravado
print(len(agenda), agenda.buscar("SOPHIA"), agenda.buscar("Yuri"), outra.buscar("heitor"))
```

```text
2 21 99999-0001 None 24 98888-0002
```

O menu de texto do Capítulo 8, o laço com `input`, continua existindo, numa função `menu(agenda)` no fim de `programas/agenda.py`; ele só pergunta e mostra, e deixa todo o trabalho para os métodos. Duas vantagens vêm de graça: o programa pode ter **várias agendas** ao mesmo tempo (`pessoal = Agenda("pessoal.json")`, `trabalho = Agenda("trabalho.json")`), o que as funções, presas a um único nome de arquivo, não permitiam; e o `__len__` faz `len(agenda)` funcionar como em qualquer dicionário.

(sec-c15-10)=
## 15.10 Um aplicativo Tkinter como classe

O conversor de temperatura do Capítulo 5 montava a janela dentro de uma função e definia o *callback* `converter` dentro dela, para que ele enxergasse a caixa de entrada e a `StringVar` do resultado. Com uma classe, a janela **é** o objeto: a classe herda de `tk.Tk`, os *widgets* que os métodos usam viram atributos, e o *callback* vira um método. Trecho de `programas/conversor_classe.py` (a função `converter_texto`, a lógica sem janela, é a do Capítulo 5):

```python
import tkinter as tk


class Conversor(tk.Tk):
    def __init__(self):
        super().__init__()                      # monta a janela de tk.Tk
        self.title("Conversor de temperatura")
        self.resizable(width=False, height=False)

        self.entrada = tk.Entry(self, width=10)
        self.entrada.grid(row=0, column=0, padx=(10, 0))
        tk.Label(self, text="\N{DEGREE FAHRENHEIT}").grid(row=0, column=1)
        tk.Button(self, text="\N{RIGHTWARDS ARROW}",
                  command=self.converter).grid(row=0, column=2, pady=10)
        self.resultado = tk.StringVar(value="\N{DEGREE CELSIUS}")
        tk.Label(self, textvariable=self.resultado, width=22).grid(row=0, column=3)

    def converter(self, evento=None):
        self.resultado.set(converter_texto(self.entrada.get()))
```

Para abrir a janela, basta `Conversor().mainloop()`; o resultado está na Figura [%s](#fig-c15-4). Três detalhes:

* **`super().__init__()`** chama o `__init__` de `tk.Tk`, que cria a janela de verdade. Depois dele, `self` é uma janela, e `self.title(...)` funciona como `janela.title(...)` funcionava. A herança não serve só para as suas classes: você pode herdar das classes de qualquer biblioteca.
* **Só viram atributos os *widgets* que algum método usa depois** (`self.entrada`, `self.resultado`). Os rótulos fixos e o botão são criados e posicionados na mesma linha, sem nome.
* **`command=self.converter`** passa o **método** como *callback*, sem parênteses, como você passava uma função no Capítulo 3. O método encontra a entrada e o resultado em `self`, sem variáveis globais.

:::{figure} figuras/fig04_conversor_classe.png
:label: fig-c15-4
:width: 50%

O conversor de temperatura escrito como a classe `Conversor`, filha de `tk.Tk`, depois de converter 98,6 °F. A janela é igual à do Capítulo 5; muda só a organização do código.
:::

:::{tip} Ideia-chave
Uma classe junta dados e as funções que mexem neles. Escreva uma quando várias funções compartilham os mesmos dados (a agenda e o seu arquivo, a janela e os seus *widgets*) ou quando você precisa de várias "cópias" independentes da mesma coisa (vários humanos, várias agendas). Para uma conta isolada, uma função continua sendo a ferramenta certa.
:::

(sec-c15-11)=
## 15.11 Prática computacional

O caderno deste capítulo (`pratica.ipynb`, com os programas na pasta `programas/`) refaz os exemplos do texto e propõe as seguintes tarefas:

1. **A classe `Humano`:** criar objetos, chamar métodos, mudar atributos e conferir com `assert` que o estado muda como esperado.
2. **Métodos especiais:** escrever `__str__` e `__eq__` para uma classe `Ponto` e testá-los.
3. **Herança:** a classe `Uerjiano`, a substituição de `esta_feliz` e a validação do curso, com um teste que confirma que um curso inválido levanta `ValueError`.
4. **Uma classe sua:** `ContaBancaria`, com depósito, saque (que recusa saque maior que o saldo) e extrato, escrita a partir dos testes.
5. **A agenda como classe:** usar `Agenda` com um arquivo em `saidas/` e acrescentar um método `remover`.
6. **O conversor como classe** (abre uma janela; rode no seu computador).

:::{note} Trabalhando com um assistente de programação
Classes são um bom assunto para pedir ajuda a um assistente, desde que **você escreva os testes primeiro**. Para a `ContaBancaria`, por exemplo: (i) uma conta nova tem saldo zero; (ii) depositar 100 e sacar 30 deixa saldo 70; (iii) sacar mais que o saldo levanta `ValueError` e **não muda o saldo**; (iv) um depósito negativo é recusado; (v) duas contas criadas separadamente não compartilham o saldo. Erros típicos dos assistentes neste assunto: criar atributos fora do `__init__`; esquecer de chamar `super().__init__()` numa classe-filha; usar uma lista ou um dicionário como valor padrão de um parâmetro do `__init__` (`def __init__(self, contatos={})`), o que faz todos os objetos compartilharem o **mesmo** dicionário; criar hierarquias de herança longas onde uma composição simples bastaria; e escrever métodos que imprimem em vez de devolver, o que impede os testes.
:::

## Resumo do capítulo

1. Todo valor em Python é um **objeto**, de uma **classe** (o seu tipo). Um objeto guarda **atributos** (lidos sem parênteses: `a.shape`) e sabe fazer **métodos** (chamados com parênteses: `texto.lower()`).
2. `class Nome:` define uma classe; chamar `Nome(...)` cria um objeto (uma **instância**). O método especial `__init__` roda na criação e é o lugar de criar **todos** os atributos.
3. Todo método recebe o próprio objeto como primeiro parâmetro, `self`: `obj.metodo()` é o mesmo que `Classe.metodo(obj)`. Dentro do método, `self.x` é o atributo `x` **deste** objeto.
4. Prefira métodos que **devolvem** valores a métodos que só imprimem: eles podem ser testados. Métodos especiais como `__str__`, `__len__` e `__eq__` fazem `print`, `len` e `==` funcionarem com os seus objetos.
5. **Herança** (`class Filha(Mae):`) é a relação "é um": a filha recebe tudo da mãe, acrescenta e **substitui** métodos; `super()` chama a versão da mãe, em especial `super().__init__(...)`. **Composição** (um objeto como atributo de outro) é a relação "tem um".
6. `raise ValueError(...)` no `__init__` impede a criação de objetos inválidos; quem cria o objeto pode tratar o erro com `try`/`except`. **Atributos de classe** são compartilhados por todos os objetos.
7. Classes moram em módulos (`from uerj import Humano`). Projetos anteriores ficam mais organizados como classes: a `Agenda` guarda o arquivo e os contatos; o `Conversor` é uma janela (`tk.Tk`) com os *widgets* como atributos e o *callback* como método.

## Glossário

**Atributo:** valor guardado num objeto (`obj.nome`). **Atributo de classe:** atributo definido no corpo da classe, compartilhado por todos os objetos dela. **Atributo de instância:** atributo criado com `self.` (em geral no `__init__`), próprio de cada objeto. **Classe:** a receita de um tipo de objeto; define os seus atributos e métodos. **Classe-filha (subclasse):** classe que herda de outra. **Classe-mãe (superclasse):** classe da qual outra herda. **Composição:** usar um objeto como atributo de outro (relação "tem um"). **Construtor:** o método que prepara um objeto novo; em Python, o `__init__`. **Estado:** os valores dos atributos de um objeto num dado momento. **Herança:** mecanismo pelo qual uma classe recebe os atributos e métodos de outra (relação "é um"). **Instância:** um objeto de uma classe; "instanciar" é criar o objeto. **Método:** função definida dentro de uma classe, chamada a partir de um objeto (`obj.metodo()`). **Método especial (*dunder*):** método com dois sublinhados de cada lado (`__init__`, `__str__`, `__len__`), chamado pelo próprio Python numa operação da linguagem. **Módulo:** arquivo `.py` cujas definições podem ser importadas. **Objeto:** um valor com um tipo, atributos e métodos; em Python, tudo é objeto. **`self`:** o primeiro parâmetro de todo método; é o objeto sobre o qual o método age. **Substituir (*override*):** redefinir na classe-filha um método que já existe na mãe. **`super()`:** dá acesso aos métodos da classe-mãe de dentro da classe-filha.

## Exercícios

**Conceituais**

1. Explique a diferença entre classe e objeto usando o tipo `list` como exemplo. Quantas classes e quantos objetos há em `a = [1, 2]; b = [1, 2]; c = a`?
2. Para cada par, diga se a relação é "é um" (herança) ou "tem um" (composição): carro e motor; carro e veículo; janela e botão; triângulo e polígono; agenda e contato; `Conversor` e `tk.Tk`.
3. Por que é melhor criar todos os atributos no `__init__`, mesmo os que só terão valor depois? Que erro isso evita?
4. Qual é a diferença entre um atributo de classe e um atributo de instância? Dê um exemplo em que cada um é a escolha certa.

**Leia o código**

5. O que este código imprime? Responda sem rodar e depois confira.

   ```python
   class Contador:
       def __init__(self):
           self.valor = 0
       def somar(self, n=1):
           self.valor += n
           return self.valor

   a = Contador()
   b = Contador()
   a.somar()
   a.somar(5)
   print(a.valor, b.somar(), a.valor)
   ```

6. Uma classe `Cachorro(Animal)` tem um `__init__(self, nome, raca)` que só faz `self.raca = raca`, e um método `falar` que imprime `f"{self.nome} faz au au"`; o `__init__` de `Animal` guarda `self.nome = nome`. O que acontece em `Cachorro("Rex", "vira-lata").falar()`? Qual é a mensagem, e qual é a correção?
7. Uma classe `Termometro` define `def __str__(self): print(f"{self.celsius} °C")`. Por que `print(t)` dá erro, e qual é a correção?

**Computacionais (no caderno do capítulo)**

8. Acrescente a `Humano` um método `__eq__` que considere iguais duas pessoas com o mesmo nome e a mesma naturalidade. Teste com `assert`.
9. Escreva a classe `ContaBancaria` da [Seção 15.11](#sec-c15-11) a partir dos cinco testes da caixa "Trabalhando com um assistente de programação". Depois, crie a classe-filha `ContaEspecial`, que permite saldo negativo até um limite dado na criação, substituindo só o método `sacar`.
10. Acrescente à `Agenda` os métodos `remover(nome)` (que levanta `KeyError` com uma mensagem clara se o nome não existir) e `__contains__(nome)`, para que `"sophia" in agenda` funcione. Teste os dois com um arquivo em `saidas/`.
11. Escreva uma classe `Calculadora(tk.Tk)` com a calculadora do Capítulo 9. Que variáveis globais da versão original viram atributos? Que funções viram métodos?

## Leituras recomendadas

* @matthes2023, cap. 9: classes, herança e importação de classes, com exemplos curtos e exercícios no mesmo espírito deste capítulo.
* @downey2015, caps. 15 a 18: objetos, métodos e herança, construídos passo a passo a partir de funções.
* @ramalho2022, cap. 1: o modelo de dados do Python, isto é, como os métodos especiais fazem os seus objetos se comportarem como os tipos da linguagem (para quando você já estiver à vontade com classes).
* @pythondocs, seção 9 ("Classes"): a referência oficial, em português na tradução indicada.
* @tkinterdocs: a documentação do Tkinter, com exemplos de aplicativos escritos como classes.

## Fontes dos dados e das figuras

O capítulo não usa dados externos. A Figura [%s](#fig-c15-1) e a Figura [%s](#fig-c15-2) são diagramas desenhados com Matplotlib; a Figura [%s](#fig-c15-3) é uma simulação feita com as classes de `programas/uerj.py`; a Figura [%s](#fig-c15-4) é a captura real da janela de `programas/conversor_classe.py`. Os números de telefone dos exemplos são inventados. Todas as figuras podem ser regeneradas com `gerar_figuras.py` (o cabeçalho do arquivo traz o comando, que usa uma tela virtual).
