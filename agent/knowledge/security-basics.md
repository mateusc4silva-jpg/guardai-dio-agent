# Fundamentos de Segurança

## Vulnerabilidade, ameaça e risco
- **Vulnerabilidade:** uma fraqueza no sistema. Analogia: um disjuntor mal dimensionado.
- **Ameaça:** algo que pode explorar essa fraqueza. Analogia: uma sobrecorrente.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, multiplicada pelo estrago que causaria.

## Tríade CID
- **Confidencialidade:** só quem deve acessar, acessa.
- **Integridade:** os dados não são alterados indevidamente.
- **Disponibilidade:** o sistema funciona quando é preciso.

## Boas práticas
- Consultas parametrizadas, nunca SQL montado por concatenação.
- Validar toda entrada do usuário.
- Princípio do menor privilégio.
- Guardar senhas com hash (bcrypt ou argon2), nunca em texto puro.
- Manter sistemas e dependências atualizados.
- Registrar logs e revisá-los.

## Falhas comuns
- SQL Injection: a entrada do usuário vira parte do comando SQL.
- Senhas fracas ou padrão.
- Portas e serviços expostos sem necessidade.