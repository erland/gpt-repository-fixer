# Migrering till GPT Byggaren Engine 1.7.1

Datum: 2026-12-27. Källsnapshot: `401d7c5e379e8ca03e0031e82bd3ff07a8c128bb` (196 filer, verifierade Git blob-SHA). Senaste registrerade release 1.4.1; kandidat 1.5.0. GitHub Release-taggen styr verkliga releasen.

1. Inventering: befintliga tre modular Skills, fem aktiva targets, separat domain Engine. 223 baslinjetester passerade.
2. Projektmodell: normaliserad tidigare `-v<version>` till `-<version>`, säker kopieringsmigrering efter profilgranskning. Aktiverad Claude Plugin som sjätte target. Explicit resursägarskap bevaras; skill-schema kompletterat med projektets befintliga resurs- och core-kontrakt.
3. Motor: originalmotor 1.7.1 självtest och SHA-256-integritetskontroll passerade. Originalinstallerare och byggare användes. CI och release pinning uppdaterad. Domän-Engine bibehållen.
4. Distributioner: sex runtime ZIP, projekt ZIP och Engine ZIP. Ny automatisk `skills/start/SKILL.md`, prefixfritt plugin-ID. Custom GPT fortsatt inaktiverad.
5. Dokumentation/hygien: README, PROJECT, STATUS, plan, YAML-status och aktuella gates uppdaterade. Historiska dokument och gamla validatorer med spårbarhetsvärde bevaras; de historiska custom/release/runtime-parity-skripten är inte aktiva releasegates. Chat-validator kan läsa modular skill-projektion; OpenCode-test förväntar tre modular Skills. Domänskript och canonical beteende oförändrade.
6. Verifiering: lokal kanonisk lint och hygiene, full pytest, sex distributionsvalideringar, paketerade domain smoke, 15 rapport-renderingar, 138 resurs-hashkontroller, Knowledge, instruktions- och runtimekontrakt, Chat analys/plan och resume, leveransmanifest och SHA-256. Faktisk hostexekvering, GitHub Actions och release 1.5.0 ännu inte verifierade. Nästa: CI-granskning före merge och release.
