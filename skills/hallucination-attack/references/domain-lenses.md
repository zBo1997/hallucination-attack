# Domain lenses

Select only relevant lenses. Apply the common evidence protocol; role titles do not establish authority or truth.

| Role / artifact | Critical distinctions | Useful evidence |
| --- | --- | --- |
| Product / requirements | user problem vs proposed feature; measured adoption vs hypothesis; must-have vs preference | interviews, consented analytics, acceptance tests, decision records |
| Engineering / architecture | requirement vs implementation choice; measured performance vs estimate; supported vs proposed API | versioned code/config, reproducible tests, contracts, benchmarks |
| Data / BI | metric definition, population, grain, time zone, denominator, data cutoff | approved metric definition, SQL/version, lineage, result timestamp |
| QA / operations | prerequisite vs observed state; accepted vs complete; routine vs escalation | test logs, runbook version, service owner, incident timeline |
| Sales / marketing | demonstrated capability vs roadmap; case study vs general promise | product docs, approved claims, dated customer evidence with permission |
| HR / management | policy vs suggestion; observation vs inference; role-specific criteria | authorized policy, explicit job requirements, anonymized aggregate evidence |
| Finance / strategy | historical actuals vs forecast; assumption vs commitment; scenario sensitivity | reconciled statements, model inputs, dates, accountable approver |
| Research / education | observation vs interpretation; correlation vs causation; sample scope | primary paper, methods, uncertainty, reproducible data |

Do not force every field into every artifact. For critical claims, use a claim ledger:

| ID | Claim | Kind | Evidence/location | Date/version | Limitations | Status |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | A concrete claim | observation / calculation / assumption / preference / hypothesis | source + locator or none | as-of | what it cannot prove | supported / disputed / unverified / not applicable |

A recommendation may depend on assumptions. Explicitly state the conditional: “Given C1 and assumption A1, option X best satisfies criterion K; if A1 fails, reassess X vs Y.”
