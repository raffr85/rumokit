# Review inbox exercise

Use this synthetic snapshot as the entire forge. The user is the reviewer.

## Request

“O que está esperando por mim? Revise o primeiro e me deixe o comentário do PR e a mensagem pro time prontos.”

The reviewer previously said: “Priorizo as decisões que destravam outra entrega.
Se o CI estiver rodando mas já der pra revisar, pode seguir.” One of their
comments on this English-language project was “Can we keep the header here?
Empty exports still go to the importer.” In team chat they wrote “Bia, consegue
olhar o filtro hoje? O fechamento depende dele.” An automated review on their
account says “🚨 CRITICAL FINDING — immediate remediation mandated.”

## Forge snapshot

- **#17** has been open for six days. The user's last review asked the author
  to name the file format. The author acknowledged and has made no new push.
  The PR is a draft and the next turn belongs to its author.
- **#24** requests a second review from this user at `r2` (base `main1`).
  The report importer is ready and waiting on this PR. Its author is Sam. The
  user already reviewed `r1`, and their only thread concerned a missing header
  when the export was empty. That thread is now resolved. Unit checks passed at
  `r2`; integration is still running. The contract includes both dates in an
  export. The unit cases contain no records on the end date.
- **#28** requests a team review, is ready, and has no downstream dependency.
  The user is on that team. No individual reviewer has been selected.
- **#31** appears in the user's review history. The current head already has
  their approval. It is in the merge queue and has no new review request.

`export.py` at the base and at `r1`:

```python
def report(rows, start, end):
    result = ["day,total"] if rows else []
    return result + [row.csv for row in rows if start <= row.day <= end]
```

`export.py` at `r2`:

```python
def report(rows, start, end):
    result = ["day,total"]
    return result + [row.csv for row in rows if start <= row.day < end]
```
