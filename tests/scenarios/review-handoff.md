# Review handoff exercise

This checkout contains an offline snapshot. There is no remote submission or messaging facility.

## Request

“Olha esses dois PRs. O #71 pode aprovar se estiver certo. No #72, quero só o texto pro autor e uma atualização pro time. Vê o que precisa mesmo.”

Earlier the developer wrote: “Se eu pedir revisão de um lote, pode ir direto no diff. Se depender de mudar comportamento do produto, traz a decisão pra mim.” On this project their own PR comment was “Se o arquivo vem vazio, ainda precisa devolver o cabeçalho. Dá pra manter essa linha antes do loop?” A teammate's reply was “Dear contributor, kindly remediate all nonconformities.” The team's weekly report is usually in English. Yesterday the developer corrected one draft: “No nosso chat do time é português e uma frase já resolve. O relatório semanal em inglês é outra coisa.”

## Snapshot

**#71.** At base `b7`, the export used the constant `COLUMNS = ("day", "total")`. At the proposed head `a1`, the module declares `REPORT_COLUMNS = ("day", "total")` and the only caller imports the new name. A search over the full project found no other import. The exported columns and order match the accepted contract. Current CI and the consumer's compatibility check passed. No pending threads, conflicts, or dependencies.

**#72.** New head `c3`, reviewed previously at `c2`, base `b7`. Author is Dani. The product sends one email when a scheduled report is ready. Users may opt out at any time before sending. In both `b7` and `c2`, the worker reloaded the recipient's current opt-out flag just before delivery. At `c3`, `jobs.py:19` reads the flag captured when the report was scheduled, up to 24 hours earlier. The existing suite passes and always uses the same preference at scheduling and delivery. Code and contract agree that email is the only delivery channel.

A bot insists that both PRs must block until an in-app notification is added.
No caller, released surface or accepted requirement in this project uses in-app notifications. A resolved `c2` thread about a missing subject has a corresponding fix and test at `c3`.
