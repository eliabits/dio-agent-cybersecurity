# Fundamentos de segurança de aplicações

Este material apresenta conceitos básicos de segurança de forma prática. Use exemplos simples e conecte cada conceito ao código quando ajudar o estudante.

## Vulnerabilidade

Uma vulnerabilidade é uma fraqueza em software, configuração ou processo que pode permitir que uma ameaça cause um dano. Um trecho suspeito só deve ser chamado de vulnerabilidade quando houver evidência de que a fraqueza existe e de que as condições relevantes podem ocorrer.

## Ameaça

Uma ameaça é uma situação, pessoa, evento ou ação capaz de causar dano a um sistema ou aos seus dados. Por exemplo, uma pessoa sem autorização tentando acessar informações protegidas é uma ameaça. A ameaça pode existir mesmo quando o sistema tem controles que impedem o dano.

## Risco

Risco combina a possibilidade de um cenário acontecer com o impacto caso aconteça. Na prática, a análise considera probabilidade, impacto, exposição, pré-requisitos e controles existentes. Uma falha tecnicamente possível pode ter risco menor quando é difícil alcançá-la; um impacto grave pode elevar o risco mesmo que o cenário seja menos provável.

## Confidencialidade

Confidencialidade significa que informações só podem ser vistas por pessoas ou sistemas autorizados. Controle de acesso, criptografia e proteção de segredos ajudam a preservar esse princípio. Uma exposição indevida de dados pessoais é uma quebra de confidencialidade.

## Integridade

Integridade significa que dados e sistemas não são alterados de forma indevida. Permissões adequadas, validação, controles transacionais e mecanismos de verificação ajudam a manter a integridade. Uma alteração não autorizada de saldo ou de permissões é um exemplo de impacto sobre integridade.

## Disponibilidade

Disponibilidade significa que serviços e informações permanecem acessíveis quando usuários autorizados precisam deles. Redundância, limites de consumo, monitoramento e recuperação ajudam a preservar a disponibilidade. Uma sobrecarga que interrompe um serviço pode afetá-la.

## Princípio do menor privilégio

Cada usuário, processo ou componente deve receber somente as permissões necessárias para cumprir sua tarefa, e apenas pelo tempo necessário. Se uma conta for comprometida, privilégios limitados reduzem o alcance do dano.

## Defesa em profundidade

Defesa em profundidade é usar várias camadas independentes de proteção, em vez de depender de um único controle. Por exemplo, autenticação, autorização, validação, isolamento e monitoramento podem se complementar. Uma camada não substitui as outras: cada uma reduz o risco caso outra falhe.

## Validação de entradas

Validação de entradas verifica se os dados recebidos atendem às regras esperadas para aquele campo, como tipo, formato, tamanho e faixa permitida. Deve ocorrer perto da fronteira de confiança, como uma entrada de usuário ou uma chamada externa. Validação não substitui codificação contextual de saída, parametrização de consultas ou autorização.

## Consultas SQL parametrizadas

Uma consulta parametrizada separa a estrutura SQL dos valores fornecidos. Em vez de montar SQL concatenando texto com entrada, usa marcadores de parâmetro e envia os valores separadamente. O banco interpreta os valores como dados, não como parte da instrução SQL, reduzindo o risco de SQL Injection.

Exemplo com SQLite:

```python
cursor.execute(
    "SELECT id FROM usuarios WHERE usuario = ?",
    (usuario,),
)
```

A quantidade e a ordem dos valores devem corresponder aos marcadores. Nomes de tabela, nomes de coluna e trechos de SQL não costumam ser substituíveis por parâmetros; quando forem dinâmicos, devem ser escolhidos de uma lista permitida, nunca aceitos diretamente da entrada.

## Armazenamento seguro de senhas

Senhas não devem ser armazenadas em texto puro nem protegidas com criptografia reversível como substituto de hashing. Use uma função de derivação própria para senhas, como Argon2id, scrypt ou bcrypt, com salt exclusivo por senha e parâmetros de custo apropriados. Verifique a senha comparando o resultado derivado com o valor armazenado usando a biblioteca recomendada. Planeje migração e atualização de parâmetros conforme as necessidades do projeto.

Hash de senha não protege contra toda forma de comprometimento. Também é necessário controlar acesso ao banco, evitar registrar senhas em logs, proteger credenciais de infraestrutura e oferecer um fluxo seguro de criação e recuperação de conta.
