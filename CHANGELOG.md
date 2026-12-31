# Changelog

All notable changes to this project are documented here.

## [Unreleased]

- Repository structure: the number of automated tests shown in the tree and in the picture is the current one (409).
- READMEs: the number of automated tests is the one of the last run on GitHub (409), and 41 of them are skipped without the `[sdk]` extra.

## [0.2.5] - An abort is never refused because of the cell

### Fixed

- **An abort is never refused because of the cell:** with the cell in safe stop or fault, or with its state service not answering, the permission gate now allows an `abort` capability, and answers it even if the audit file cannot be written.
- **A line separator in a request no longer stops the gate from starting again:** the audit file is written in ASCII and read back line by line on the newline only.

### Changed

- The README files in the eight languages state the current number of automated tests, 403.
- **Sample data:** the tests and examples use invented names and addresses.

### Added

- A screenshot of the command line in the README, in the eight languages, from a real run with made-up sample data.

- READMEs: the safety note says which real machines motion commands have moved (a 3D printer and a pick and place machine, not a CNC or a laser).

### Changed

- The SDK is pinned to its release 0.8.0.2: every reference to HYDRA-UMC-SDK in this repository names the tag v0.8.0.2.
- The lock of the shared tools records the current text of `tools/status_lights.py` and `tools/universal_readme_check.py`.
- The name and e-mail of the author are now in the file headers.
- **The shared documentation policy is refreshed:** the build-script check no longer raises an error when `package.json` or its `scripts` is not an object; it reports a clear problem instead.

- **The SDK is pinned to its release 0.8.0.1:** every reference to HYDRA-UMC-SDK in this repository (dependency pins, workflow downloads and the lock file where there is one) names the tag v0.8.0.1.

## [0.2.4] - An EH3D bridge can be verified against the hub and no scheduled workflows

- **The shared project tool is refreshed:** `doctor` counts a CHANGELOG note written right under the version heading, and the ecosystem release check reports a clear problem when `repositories` is not a list.
- **The README is regenerated from its source:** the iOS app is listed as SwiftUI in the related repositories, in the eight languages.

- **A bridge of the EH3D ecosystem can be verified against this hub:** `ownerProject` now also accepts exactly `EH3D-HYDRA-BRIDGE` (a closed list, `EXTERNAL_OWNER_PROJECTS`, never a prefix), in the validator, the published JSON Schema, `catalog`/`serve-catalog --ecosystem-root` and `collect`; it is still checked against the `hydra-umc.project.json` of that checkout like every other owner, and every other name outside the `HYDRA-UMC-*`/`URTC-*` family is still refused. New tests cover the exact name, near misses, the schema/validator agreement, the owner check and the collector.

- **The shared tool lock no longer names the removed workflow:** `tools/shared_tools.lock.json` drops `dashboard-dispatch.yml`, which is not part of the repository any more.

- **No workflow runs on a timer any more:** the scheduled triggers (and the notice sent to the central dashboard, where there was one) are removed, so GitHub Actions only works on the software of this repository when it changes or when a person starts it.

## [0.2.3] - Hardening and fixes

- **The SDK is pinned to its release 0.8.0.0:** every reference to HYDRA-UMC-SDK in this repository (dependency and workflows) names that tag.

- **A web page can no longer use this service through the browser of its own machine:** with no token configured, a page opened on the same computer could point its domain at 127.0.0.1 (DNS rebinding) and read from and post to the API. While the service listens on loopback with no token, a request whose `Host` or `Origin` header does not name this machine now gets `421`; `HYDRA_UMC_CONNECTOR_HUB_ALLOWED_HOSTS` lists other names to accept (comma separated). A service with a token is not affected.

- **The gate service no longer records the caller's word as an observation:** `observedMachineState` in the request of `POST /gate/evaluate` still counts for the decision, but the answer and the audit chain now say `observed: false` and `machineStateSource: "attested"`, because the service reads no machine itself.

- **A token is no longer sent on to another address by a redirect:** requests that carry a credential followed a `3xx` answer and took the `Authorization` header with them, even to another host. A redirect is now an error: give the final address in the configuration.

- **A number too large for a float is refused instead of failing with an overflow:** every check of a finite number now goes through one helper, and a test keeps `math.isfinite` from being called anywhere else in the package.

- **The coverage floor of the tests follows the measured value:** it goes from 88 to 91 percent, so a drop in the coverage of the tests is caught by the CI.

## [0.2.2] - A stricter clear of the emergency stop and safer reads

- **The clear emergency stop is no longer only the caller's word:** when the service reads the cell (`--cell-state-url`), a cell in `SAFE_STOP` or `FAULT` never satisfies `cell.estop.clear`, and `--derive-safety-gates` (off by default) takes that gate from the reading alone. The decision and the audit say `safetyGatesSource`.
- **A human confirmation can be required to be signed with the key set of the SERVER:** `identity.confirmation_require_eddsa` (off by default) refuses HS256 confirmations.

- **Key and token files saved with a byte order mark are read:** the identity key and the data lake and cell state tokens kept the mark of a file saved as "UTF-8 with BOM", so the tokens of the server were refused. The mark is dropped now; a file in another encoding is refused with a clear message.
- **One owner manifest in another encoding is one failure, not the end of the check:** the verification of the registry stopped with an unhandled error.

- **A cut cell state answer is an unreadable cell state:** an answer cut in the middle, or one that is not HTTP, escaped the gate as an unhandled error instead of being refused like any other cell state that cannot be read.

- **The `http-get` health probe no longer follows redirects:** the module promises a connection only to a host the operator listed, but the probe used the default opener, which follows a 301, 302 or 307 to any host; a service on a listed host and port could make the hub read an internal address (the result only says healthy or not, so it was a blind request). A redirect is now an unhealthy answer, as the key-set client already did. Test added with a second server that must receive no request.

## [0.2.1]

- **The simulated fleet no longer fails by chance:** a port meant to refuse connections stays held until the test ends, so another simulated machine cannot be given the same port and answer.
- **Comments describe what the code does, not what it used to do:** the docstrings of `confirmation.py` and `sdk_gate.py` and four notes in the tests say the present behaviour and the reason for it. Comments only: no behaviour changes.
- **The SDK pin and the shared tools are up to date:** the SDK dependency names the newest release tag, and the shared tools are the canonical copies again.
- **The patterns that adapter authors write are checked for dialect and for catastrophic backtracking:** a `pattern` in `evidenceSchema` or `endpointSchema` is refused when it uses something that only Python's `re` has (named groups, inline flags, `\A`/`\Z`, back references, conditionals, possessive quantifiers), when it is longer than 256 characters, or when it can take exponential time (an unbounded repeat inside an unbounded repeat, or alternatives inside one). A pattern that was saved before this check is not run, and a value longer than 4096 characters is not matched against a pattern. `pattern_guard.py` (limits in `PatternLimits`), `tests/test_pattern_guard.py` (13 tests).
- **More tests of the health probe, and a simulation bench:** the timeout limits, the host switch, the shape of a result, unusable checks, device checks on files that are not devices and the MAVLink frame finder on hostile input (`tests/test_health_probe_edges.py`), plus `tests/test_simulation_bench.py`, which runs the real probes against simulated machines that fail in many ways and classifies a fixed-seed fleet of 40 (`docs/SIMULATION.md`). CI now measures coverage with a floor. The evidence of the project is now `simulator`.
- **A call that needs a human confirmation needs one that the SERVER signed, usable once (switch `--allow-unsigned-human-confirmation`, default off):** `POST /gate/evaluate` no longer believes the `humanConfirmed` boolean of the caller. The confirmation is the new `confirmationToken`, a short JWT that HYDRA-UMC-SERVER signs when an operator confirms in person (the same key or key set that verifies the identity of the caller): it must carry `purpose` `human-confirmation`, a unique `jti`, `iat` and `exp` at most 120 seconds apart, the `jobId`, `adapterId` and `capability` of exactly this call, and the role `admin` or `operator`. It is accepted once (a replay, a token for another call, an ordinary login token and a viewer are refused with the reason); when the call is denied for another reason the confirmation is given back, and a token that is sent is checked even with the switch on. Every decision records who confirmed and the `jti` (`confirmation`), never the token. The switch (`--allow-unsigned-human-confirmation`, or `allowUnsignedHumanConfirmation` in the settings file) brings the earlier behaviour back and is announced as a warning at start. `confirmation.py`, `TokenVerifier.verify_claims`, `tests/test_confirmation.py`.
- **The published schema refuses a name made only of white space, as the validator does:** the seven strings that were `minLength: 1` (`schemaVersion`, `protocol`, the entries of `targetKinds`, and `name`, `risk`, `requiredPermission` and `requiredCellState` of a capability) also need a visible character (`pattern: \S`), so a tool that reads only `schemas/adapter-manifest.v1.schema.json` no longer accepts what the hub rejects. `tests/test_published_schema_blank.py` (3 tests).

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.

## [0.2.0] - Active probes and more probe checks

- **Tests of the refusal paths of the CLI:** 9 new tests (a missing or damaged endpoints file, an adapter that is not in the registry, an ecosystem root that is not a directory, the settings file of the gate); no behaviour changes.
- **README: the platform statement:** a note says that where the README speaks of the CM5 it means the pilot bench that runs today, and that the target platform of HYDRA-UMC, an NVIDIA Jetson Orin NX 16 GB, is a design that has not been built or tested.
- **The MAVLink fixture names where its signing key lives:** `fixtures/uav-mavlink.json` declared `none:local-radio-link` as its authentication reference, although the bridge signs the link with a 32-byte key file when one is given. It now points to `env:HYDRA_UMC_BRIDGE_UAV_SIGNING_KEY_FILE`, the variable that holds the path of that key file (a reference, never the key), and a test keeps the reference valid and free of any literal secret.

- **Active probes, off by default:** with `HYDRA_UMC_HUB_ACTIVE_PROBES=1` in the environment AND an `active` entry in the profile of the adapter, the health checks can send a harmless order instead of only reaching the place: an MQTT PINGREQ that must be answered with a PINGRESP, the HEARTBEAT of a ground station before listening for the vehicle's, and, for `rpc-ping`, `ros2-node-alive` and `serial-probe`, the bytes the operator wrote in the profile (`sendHex`, wanted back as `expectHex`, 1 to 64 bytes each); the hub never invents an order. The result then says `active: true` and what was exchanged. Without the switch the entry is ignored, the check stays a reach check and the detail says so; `gpio-read` and the other types never send anything. 36 more tests (the device cases run where a pseudo terminal exists); not run against a real broker, vehicle or serial device.
- **The probe also runs the checks of device files, RPC, ROS 2 and MAVLink, as reach only:** `serial-probe` and `gpio-read` open the device file the profile names (`{"device": "/dev/ttyUSB0"}`, a path under `/dev/`) without reading from it; `rpc-ping` and `ros2-node-alive` connect to the declared port without asking the call or the node; `mavlink-heartbeat` waits for a MAVLink 1 or 2 HEARTBEAT frame with a valid checksum on a TCP port. Each result says what it proved in `checked` (`device-open`, `tcp-reach`, `mavlink-heartbeat`). Tested with sockets, a faked and a real character device and a streamed heartbeat; no serial port, GPIO line, ROS 2 graph or autopilot was involved.

## [0.1.9] - The build test of the repository compiles only on CI or when allowed: for the stacks that compile (rust, go, android, flutter, firmware-c), tools/buildtest.py prints BUILDTEST=SKIPPED with exit status 2 on a plain PC, never a... (and 3 more changes)

- **The build test of the repository compiles only on CI or when allowed:** for the stacks that compile (`rust`, `go`, `android`, `flutter`, `firmware-c`), `tools/build_test.py` prints `BUILD_TEST=SKIPPED` with exit status 2 on a plain PC, never a pass; `ALLOW_LOCAL_BUILD=1` allows it and a CI runner always may. The `python` and `node` stacks are not locked.

- **The gate service takes the identity key of the family from the same variable as the other services:** `HYDRA_UMC_CONNECTOR_HUB_IDENTITY_KEY_FILE` names the file with the key (after `--identity-key-file` and before the settings file), so the identity command of the operating system can hand the key to the hub like to every other service. The verifier of the hub is unchanged: it still refuses a caller without a token, still takes the EdDSA key set of the server and now has tests with the short token of the family (HS256, username, role and expiry, no issue time).

- **The switch for a caller with no identity can be read and changed while the gate runs:** `GET /gate/settings` and `POST /gate/settings` (administrator with a signed token only; turning it on asks for `confirm: true` and needs a loopback address). The change is written to the `--config-file`, recorded in the audit chain with who made it, and the caller with no identity cannot use the route. It stays off by default.
- **The gate service verifies the EdDSA tokens of the SERVER with its public key set.** The new block `identity` of the settings file names `jwks_url` (`https`, or `http` to a loopback address; read with a cache, a time to live and a least time between reads), and `accept_hs256` (default on, so no deployment breaks) keeps the HS256 key of `--identity-key-file` working only while the configuration allows it. The algorithm comes from the configuration and never from the token: `none`, HS384, RS*, ES*, a public key used as an HS256 secret, a missing, unknown or spoofed `kid`, a missing or past `exp` and an `nbf` or `iat` in the future are refused. An unknown `kid` makes the hub read the key set again, at most once per `jwks_min_refetch_s`; if the SERVER cannot be reached and the cache is out of date, the request is refused. The Ed25519 check is in pure Python (no new dependency). 15 new tests with a fake local key set and ephemeral keys (rotation, forged tokens, cache, limit of reads, fail-closed, settings).

## [0.1.8] - The gate answers only to a caller with a token signed by the server, whose role decides what it may do, and every decision records who asked; the shared static token is removed

- **Property-based tests of the identity check:** `tests/test_property_identity.py` (seeded generated cases, no new dependency) checks that no manipulated, expired, not-yet-valid, wrong-algorithm, foreign-key or wrongly shaped token gives an identity, that a viewer or an unknown role never decides, that the length limit of a token and the minimum length of the key are exact, and that any text gives an `IdentityError` and nothing else. A local mutation run killed 100 of 106 mutants the first time and 103 after the tests it pointed to were added; the method and the figures are in `docs/TESTING_STRATEGY.md`. The mutation run is not part of the CI.
- **A token whose `exp` or `nbf` is not a finite number is refused, and a name is no longer taken for a loopback address:** `NaN` compares false with everything, so a signed token with `"exp": NaN` never expired; and `is_loopback` accepted any text that began with `127.` (such as `127.example.com`), which matters for the address the gate service is told to listen on. Both are now strict (the address must be a real loopback address), with tests.
- **The gate service asks who is calling, and by default refuses anybody without a signed token of HYDRA-UMC-SERVER.** `serve-gate` verifies the token that the SERVER issues at login (HS256 JWT, claims `username`, `role`, `exp`, key from `--identity-key-file`) and does not evaluate a request without a valid one (absent, expired, tampered, foreign key or another algorithm), answering with the reason. The role travels in the token: `admin` and `operator` may ask for a decision, `viewer` may only read the audit. Each audited decision records `caller`. **Breaking:** `--token-file` (a shared static bearer token) is gone.
- **Switch `--allow-loopback-no-identity` (or `allowLoopbackNoIdentity` in `--config-file`), off by default,** answers a caller on this machine that has no token; it is accepted only when the service listens on a loopback address, and the service does not start without a key or the switch.
- **Bench test script:** `docs/BENCH_TESTS.md` lists the probe checks that need real services, all marked not executed.

## [0.1.7] - Real health checks, a manifest owned by each bridge and the write gate as an HTTP service with a hash chain

- **The declared health checks are run (off until a profile of places is given).** `probe --registry-dir DIR --endpoints-file FILE` (and `serve-catalog --endpoints-file FILE`, which adds `GET /probe/<adapterId>`, cached for five seconds) runs the `healthCheck` of a manifest against the place the operator listed for that adapter (`{adapterId: {host, port, scheme}}`; a manifest or a request never names a place). `http-get`, `tcp-connect`, `mqtt-ping` (a CONNECT answered by an accepting CONNACK) and `opcua-read` (an OPC UA Hello answered by an Acknowledge; the node itself is not read, and the result says `checked: opcua-hello`) are run for real, TLS is always verified; every other type (`serial-probe`, `gpio-read`, `rpc-ping`, `ros2-node-alive`, `mavlink-heartbeat`, `mqtt-topic-recent`) is reported as unsupported and never as healthy.
- **Each bridge publishes its own manifest and the hub collects it.** `collect --ecosystem-root DIR --registry-dir DIR [--apply]` gathers `docs/adapter-manifest.json` (or `docs/adapter-manifests/*.json`) from the checkouts of the projects into the registry. A manifest is collected only when it is valid, its `ownerProject` is the checkout it was found in and that checkout's own `hydra-umc.project.json` says the same name, and its `adapterId` is not already taken by another project. Without `--apply` it only reports.
- **The capability gate as an HTTP service with an audit chain.** `serve-gate --registry-dir DIR --token-file FILE --audit-file FILE` serves `POST /gate/evaluate`, `GET /gate/audit` and `GET /health`. A bearer token of at least 16 characters is required for everything but `/health`. Every decision is appended to a JSON-lines audit file, chained by hash and, with `--audit-key-file`, sealed with an HMAC, before the answer is given; if the line cannot be written the answer is a denial, and a file that does not verify stops the start. With `--cell-state-url` (the `GET /state` of HYDRA-UMC-SAFETY-ZONES or anything that answers `{state, timestamp_utc}`; `--cell-state-max-age-s`) the service reads the cell state itself and ignores the caller's claim, and a provider that is down or old is a denial; `--datalake-url` also sends each decision to HYDRA-UMC-DATALAKE. The manifest is looked up by `adapterId` in the registry; a request cannot name a file or a URL.

- **`GET /metrics` in the text format of Prometheus:** the version, the uptime, the responses by class of status (2xx to 5xx) and the health, the aggregate of the checks of the service (the registry directory is still there); only numbers about the service, never a path, an address, a token or a body. Open like `/health`. The code is the canonical `service_metrics.py` of HYDRA-UMC-SDK, copied byte for byte. 3 tests against a real server.

## [0.1.6] - The published JSON Schema is run on the fixtures and the README says what is shipped

- **The published JSON Schema is run on the fixtures:** besides the checks that its fields and patterns match the validator, the tests now evaluate `schemas/adapter-manifest.v1.schema.json` itself (with a small built-in evaluator, no new dependency; a keyword it does not know fails) against every valid fixture, which must pass, and every invalid one, which it must refuse as the validator does.
- **The notes of the project manifest no longer carry a hand-written test count:** the counts went out of date at every change; the number of tests is stated by the README, which is checked against the code.
- **README in the universal layout:** the README and its seven translations follow the layout that the four families share (22 sections in a fixed order), with an architecture picture and a repository-structure picture drawn from `docs/architecture.json` and `docs/structure.json`; the CI validator checks both pictures and the file tree. Where the repository has a service or an MQTT transport, the README now says how to start it and which environment variables it reads.

- **The layout of the README is checked in the CI:** the validator runs `tools/universal_readme_check.py` and lists, as a warning, what differs from the universal layout of the README.
- The README in the eight languages says that the four planned deliveries are shipped in six parts, as the list that follows shows.

## [0.1.5] - Building no longer changes the version; raising it is the explicit `bu

- Building no longer changes the version; raising it is the explicit `bump` command (`python tools/hydra_project_tool.py bump`). The build scripts only report the version they built, and CI fails if a build script runs a bump.
- The build and run scripts use the Python of the `.venv` directly instead of an activate script, and create the venv with the `py` launcher when there is one; CI fails if a script activates a venv.
- `docs/MATURITY_CRITERIA.md` now agrees with the manifest and the READMEs: the three exit criteria are marked as met, each pointing to the tests that verify it, and the project is labelled `functional` (the document still called it `scaffolding`).
- **Sealed, hash-chained certification records** (`ledger.py`, opt-in): `certify --key-file FILE` writes each record with its sequence, the sha256 of the previous file and an HMAC-SHA256 seal under the operator's key, plus a sealed `.chain-head.json`; the new `verify-certifications --dir D --key-file FILE [--strict]` fails on an edited record, a record removed from the middle or the start or the end, a forked chain, a rewritten head, a wrong key, and, with `--strict`, a record outside the chain. One writer at a time (a lock file that goes stale). Without a key nothing changes and the sealed files still load with `certifications`. It is an HMAC, not a signature: whoever holds the key can rewrite the chain. 18 new tests (188 in all). Not used against a real certification folder yet.
- The banner follows the animated style of the ecosystem banners, with the name, the kind and the technologies of the project.
- Added `tools/hydra_project_tool.py`: the same `validate`, `test`, `version`, `status` and `bump` commands in every repository. The checks run with `HYDRA_UMC_CI=1` and fail if the version changes; only `bump` changes it.
- The SDK is now fetched at a release tag instead of the main branch, so a change of the SDK cannot break this repository by itself.
- The SDK is pinned to 0.3.6, whose gate refuses a write when the caller did not read the state of the machine. A write capability now needs `observed_machine_state` (`--observed-machine-state` on the CLI); the claimed `machine_state` alone is refused. A caller that really cannot read the machine opts in explicitly with `allow_unobserved` (`--allow-unobserved`), and every answer now carries `observed` (false for that opt-in). The documentation and the tests cover the refusal, the opt-in and the observed case.

## [0.1.4]

- Build version synchronized with `hydra-umc.project.json` and the repository-native version source.
- The licence is written as GPL-3.0-or-later in every header and in the package metadata.

## [0.1.3] - A gate that says what it is worth, robust against hostile files, four-component SDK versions

- **The capability gate is documented as advisory, and can use an observation.** Every fact it evaluates (permissions, human confirmation, safety gates, cell mode, cell and machine state) is attested by the caller, so a decision is only as good as the caller. The README example that showed a write capability being allowed with no attestation at all is replaced by one that is true, `docs/CAPABILITY_GATE.md` says what a decision is worth, and a caller that can read the machine passes `observed_machine_state` (`--observed-machine-state`), which the SDK gate uses instead of the claim.
- A capability call dated more than 5 seconds in the future is denied: its negative age passed every freshness check.
- **SDK versions of four components** (`0.8.0.0`) are understood in `sdkCompatibility` and in the installed version; before this a write or abort capability would have been denied for every adapter once the SDK moved to them. The optional SDK is installed from its `v0.3.2` tag instead of from `main`.
- **One bad file no longer breaks the catalog:** a document nested thousands of levels deep raised `RecursionError` inside the scan and made the catalog server drop the connection of `/health`, `/catalog` and `/catalog/<id>`; it is listed under `invalidFiles` now, and any other unexpected failure on one file is reported for that file only. A certification record that is not an object, or has no valid `certifiedAt`, is skipped instead of making `certifications` crash.
- The catalog publishes the manifest's file name as `sourcePath` instead of an absolute path on the server; a query string or a trailing slash no longer makes `/catalog` a `404`; `If-None-Match` accepts a list of tags and weak tags; `serve-catalog --ecosystem-root` lists only the adapters whose `ownerProject` is confirmed (the others appear under `unverifiedOwners`), as `catalog --ecosystem-root` already did.
- `authenticationRef` is stricter: after `env:` only the name of an environment variable (upper case, digits, `_`) is accepted, so a literal secret pasted after the prefix is refused, and the other prefixes accept only identifier or store-path characters. JSON Schema `integer` accepts `1.0`. The published schema carries the same patterns.
- **The `industrial-opcua` fixture describes the OPC-UA server** (anonymous read of the address space, health check on the `ServerStatus` node by NodeId) instead of an OPC-UA client that project does not implement.
- The CLI reports an unreadable evidence file or an unwritable certification directory as an `ERROR` instead of a traceback; unused imports were removed; the CI step that runs the tests has its own name. 165 tests (34 are skipped when the optional SDK is not installed).

## [0.1.2] - Broken registry files and idle connections

- A manifest file in the registry that is not valid UTF-8 no longer takes the whole catalog down: it is listed under `invalidFiles` (the `UnicodeDecodeError` was not caught, so one such file made every scan, `/health` and `/catalog` fail), and a file over 1 MB is listed as invalid without being read.
- The catalog server drops a connection that stays idle for 15 seconds instead of holding a thread forever, and answers `503` with a JSON error (instead of dropping the connection with a traceback) when the registry directory disappears under it.
- Added 4 tests for all of the above (143 in total, 31 of them skipped when the optional SDK is not installed); corrected the README test count and sample version line in every language and documented the behaviour.

## [0.1.1] - SDK-gate tests run in CI, Portuguese README

- **CI now runs the SDK-gate tests:** the workflow installed only `.[dev]`, so the 31 tests of the safety-gate integration (`tests/test_sdk_gate.py`, which call the real `HYDRA-UMC-SDK` `evaluate_job()`) were skipped on every CI run and the gate was never exercised there. It now installs `.[dev,sdk]` and prints the skip reasons; with the SDK present the whole suite passes (139 tests, 108 without the optional extra).
- **Docs:** the test count in the README was out of date (113) and now states 139 with the `[sdk]` extra and how many skip without it, and a README in Portuguese (`README_por.md`) joins the other translations.

## [0.1.0] - Published JSON Schema for the adapter manifest

- **`schemas/adapter-manifest.v1.schema.json`:** the adapter manifest contract as a JSON
  Schema document (required fields, enumerations, patterns, the write/abort capability
  requirements). `schema.py` remains the reference validator; six new tests compare the
  published file against it and against every valid and invalid fixture, so the two cannot
  drift apart unnoticed. Documented in `docs/ADAPTER_MANIFEST.md`.

## [0.0.9] - the catalog gained a real, deterministic snapshot version and a real conditional-GET

`build_catalog()` itself stays a fresh per-call directory scan (Delivery
2's own deliberate design - a registry directory is real, live
filesystem state, never cached), but nothing let a caller cheaply tell
"has this catalog changed since I last saw it" without diffing the
whole body itself. New `registry.catalog_snapshot_version()`: a real
SHA-256 over the catalog's own canonical content - deterministic (two
scans of an unchanged registry always agree), changes if and only if a
real adapter is added/removed/edited or a file starts/stops failing
validation.

- `catalog` (CLI) now always includes `snapshotVersion` in its output.
- `GET /catalog` (`serve-catalog`) now sends it as a real `ETag` header
  and honors `If-None-Match`: a matching value gets a real, honest `304
  Not Modified` (empty body) instead of the full catalog - the real
  "transactional reload" half, since every response is still one
  complete, freshly-rescanned comparison, never a partial/torn one.

7 new tests (133 passed).

## [0.0.8] - ownerProject was only ever checked as a non-empty string, never verified against a real project

Two real, independent layers, neither one alone sufficient:

- **Shape check (`schema.py`).** New `PROJECT_NAME_PATTERN` (mirrors
  HYDRA-UMC-SDK's own) rejects an `ownerProject` that does not even look
  like a real `HYDRA-UMC-*`/`URTC-*` project name - a typo or a made-up
  value used to pass `validate_adapter_manifest()` just as cleanly as a
  real one.
- **Existence check (`registry.py`'s new `verify_catalog_owners()`).**
  For a real batch of catalog entries against a real ecosystem root,
  confirms the claimed owner project's own `hydra-umc.project.json`
  actually exists AND self-identifies with that same name - the same
  self-consistency check HYDRA-UMC-LOCAL-TECHNICIAN's own
  `resolve_project_manifest_path()` already applies, ported here. Wired
  into the real CLI as a new, optional `catalog --ecosystem-root <dir>`
  flag - omitted, nothing changes (only the shape check runs, same as
  before); given, every failure is reported under a new
  `unverifiedOwners` key and fails the command's own exit code.

7 new tests (126 passed).

## [0.0.7] - textual booleans, unhashable schema types, non-finite freshness

- `CapabilityCallRequest.human_confirmed` was a plain `bool`
  type hint with no runtime check. The literal string `"false"` is
  truthy in Python, so a caller wiring this dataclass up from
  loosely-typed input (a future HTTP/JSON layer, a query string) that
  passed textual `"false"` instead of a real bool would have it treated
  as an actual human confirmation. Fixed: `__post_init__` now rejects any
  `human_confirmed` that is not a real `bool`.
- `_validate_schema_shape()`'s own `schema_type not in
  _JSON_SCHEMA_TYPE_CHECKS` hashes `schema_type` to look it up - a
  malformed `"type"` that is itself unhashable (a list or object) raised
  `TypeError`, taking down this validator instead of returning it as a
  real problem found, contradicting this function's own "never raises"
  docstring. Fixed: guarded with `isinstance(schema_type, str)` first,
  same pattern `validate_against_json_schema_subset()` already used for
  the identical lookup.
- `_policy_denials()`'s request-freshness check compared
  `age > max_age` directly. NaN compares `False` against everything, so
  a non-finite `requested_at` (or `now`) silently passed as "not stale"
  instead of being rejected - defeating the fail-closed guarantee the
  "expired gate" scenario below exists for. Fixed: a non-finite age is now
  rejected explicitly before the threshold comparison runs.

## [0.0.6] - Real "version incompatible" and "expired gate" checks

2 of the 5 real scenarios this project's own certification flow names
(malicious ID, incompatible version, duplicate certificate, missing
confirmation, and an expired gate) were found not implemented at
all - not merely untested:

- **Version incompatible**: `sdkCompatibility` (required since Delivery
  1, a real `>=X.Y.Z` constraint every fixture already declares) was
  only ever checked for being a non-empty string - its actual meaning
  against the REAL installed `hydra_umc_sdk.__version__` was never
  evaluated anywhere. New `schema.check_sdk_compatibility()` (pure
  logic, no SDK import needed) is now checked in
  `evaluate_capability_call()` right where the optional dependency
  already becomes available, before any `BridgeJob` is ever constructed.
- **Expired gate**: a write/abort request built long before
  it is actually evaluated is now denied - the cell/machine state it
  attests to may no longer hold by then. New `CapabilityCallRequest.
  requested_at` (defaults to "now", so every existing caller keeps
  behaving exactly as before) checked against a real, optional
  per-manifest `maxRequestAgeSeconds` (a conservative 30s ecosystem
  default applies when a manifest doesn't declare one).

Both checks are read-exempt, same as every other policy check this
module already enforces - a read capability still never
touches the optional SDK dependency at all. `evaluate_capability_call()`
gains an optional `now=` parameter for real, deterministic freshness
tests instead of a flaky `sleep()`.

Verified: full pytest suite (113/113, 21 new), `tools/ci_validate.py`
PASS (incl. a 7-language README version-string fix this surfaced).

## [0.0.5] - Docs only: real client integration has started

No code changed here - HYDRA-UMC-SERVER is now a real consumer of this
project's own `serve-catalog` (`GET /api/adapters`,
`GET /api/adapters/:adapterId`), proven end to end against a real spawned
`serve-catalog` process, this project's own real `fixtures/`, and a real
Server instance (see HYDRA-UMC-SERVER's own
`tools/verify_connector_hub_relay_contract.mjs`) - never a mock on either
side. Also built as a real wheel and installed into a venv outside this
project's own checkout, then driven from there (`catalog`/`serve-catalog`
against the real `fixtures/`), confirming the packaging itself works, not
just an editable install. README's own ROADMAP (and its 6 translations)
updated to drop the stale "No real client integration yet" line -
Studio/Suite/Updater calling `gate` themselves is still real, separate,
future work.

## [0.0.4] - Real regressions found by a second review pass

A second review pass found 4 more real
issues, each reproduced first against a real fixture/fixture-derived
request (no network/hardware), then fixed with new regression tests:

- **The capability gate ignored every permission/
  confirmation/gate a write or abort capability itself declared.**
  `evaluate_capability_call()` forwarded straight to HYDRA-UMC-SDK's own
  generic READY/IDLE motion gate - `cnc-grbl.json`'s own `sendControlByte`
  (`requiredPermission=cnc.control.send`, `requiredCellState=supervised`,
  `requiresHumanConfirmation=true`, plus the manifest's own
  `requiredSafetyGates`) came back `allowed=true` with a READY/IDLE cell
  and ZERO evidence any of those four requirements were actually met.
  `CapabilityCallRequest` now carries the caller's own real attestation
  (`granted_permissions`/`cell_mode`/`human_confirmed`/
  `satisfied_safety_gates`); every one of the four is checked, fail-closed,
  BEFORE the optional SDK dependency is even imported - dropping any
  single one denies the call. See `docs/CAPABILITY_GATE.md` and the new
  `gate` CLI flags (`--permission`/`--cell-mode`/`--human-confirmed`/
  `--safety-gate`).
- **`adapterId` could escape the certification directory.**
  `validate_adapter_manifest()` accepted `adapterId: "../escaped"`, and
  `save_certification_record()` joined it straight into a real file path
  with no containment check - a real file could land outside the
  operator-chosen certs directory. `adapterId` is now restricted to a
  safe charset (letters/digits/`-`/`_`, matching every one of this
  repo's own 10 real fixtures), and `save_certification_record()` ALSO
  independently verifies the resolved path stays inside the target
  directory - belt-and-suspenders, since a `CertificationRecord` built
  directly (`from_dict()` on untrusted JSON) never goes through the
  manifest validator at all.
- **The certification store was not actually append-only.**
  Saving a second, DIFFERENT `CertificationRecord` under the same
  `certification_id` silently overwrote the first, despite
  `docs/CERTIFICATION.md` and this module's own docstring promising
  "never overwritten". Records are now created with real, atomic
  `O_CREAT|O_EXCL` semantics (`open(path, "x")`); a second write of the
  byte-for-byte SAME record is a harmless idempotent no-op, a different
  one under the same id is refused outright.
- **The evidence-schema validator accepted wrong types and
  could raise.** `{"type": "number"}` accepted a real Python `bool`
  (`isinstance(True, int)` is true); a `pattern` that is not a valid
  regex raised `re.error`; a non-string `required` entry raised
  `TypeError` (`key not in instance` on an unhashable key) - despite the
  function's own docstring promising "never raises". Both are now
  handled as real, reported errors, never an exception; a manifest whose
  own `endpointSchema`/`evidenceSchema` is malformed in one of these
  ways is now rejected by `validate_adapter_manifest()` itself, before
  it can ever reach a real evidence check.

## [0.0.3] - Real regressions found by independent revalidation

A review pass reproduced 4 real
issues against this project's own v0.0.1/v0.0.2 code (each with a real
fixture/probe, no network/hardware involved). All 4 are fixed here,
each with a new regression test:

- **A `write`/`abort` capability's `risk`/`requiredPermission`/
  `requiredCellState` only checked presence, not real content.**
  `"risk": []`, `"requiredPermission": {}` or `"requiredCellState": "
  "` all used to pass with `errors=[]` - none of them equal `None`/`""`,
  the only two values the old check rejected. Each of the three must
  now be a real, non-empty string.
- **`validate`'s CLI crashed on a well-formed JSON document that is not
  an object.** A bare `[]`/`123`/`"text"` top-level document produces a
  real, non-empty `errors` list from `validate_adapter_manifest()`, but
  the CLI then called `data.get('adapterId')` unconditionally - a real
  `AttributeError` on anything that isn't a dict. Now only accesses
  `.get()` when `data` actually is one.
- **`authenticationRef` accepted a real prefix with nothing after it,
  and two capabilities could share the same name.** `"env:"` alone
  cannot be resolved to any real credential location; two capabilities
  named the same thing cannot be unambiguously selected by a future
  catalog/gate caller. Both are now real, rejected errors.
- **Documentation accuracy:** the adapter-manifest contract has 14
  top-level fields, not 13 (fixed in `schema.py`'s own docstring and
  all 7 README languages); the `build-test.sh` claim of "runs the same
  checks as `build.sh`... the command this project's own CI actually
  runs" was true for the compile step but false for the test suite -
  `build-test.sh` only ever compiles, it never runs `pytest`; CI runs
  `pytest` as its own, separate, later step. Wording corrected in all 7
  languages. The `ownerProject` test now checks each fixture's own
  exact, fixed real owner (not merely a `HYDRA-UMC-` prefix).
- 7 new regression tests (65 total), each reproducing an explicit
  exact scenario before the fix and passing after it.

## [0.0.2] - Deliveries 2-4: catalog, SDK safety gate, certification records

- **`registry.py` + `catalog` / `serve-catalog` (Delivery 2)** - scans a
  real directory of adapter manifests (non-recursive, so a nested
  `fixtures/invalid/` never joins a real catalog), keeps only the ones
  that pass `schema.py`'s own structural validator, and builds a stable,
  `adapterId`-sorted summary catalog. `serve-catalog` exposes it over a
  real, GET-only `http.server` (`/catalog`, `/catalog/<adapterId>`,
  `/health`) - there is no `do_POST`/`do_PUT` anywhere in the module, so
  any write attempt gets a real, honest 501, not a silently-unprotected
  route. Two duplicate files declaring the same `adapterId` reject the
  second one rather than letting either shadow the other.
- **`sdk_gate.py` + `gate` (Delivery 3, [P0])** - real integration with
  HYDRA-UMC-SDK's own `bridge_contract.evaluate_job()`, never a second,
  competing safety-gate implementation. A `read` capability is always
  allowed without touching the SDK at all; a `write`/`abort` capability
  builds a real `BridgeJob` (abort maps to `JobPhase.ABORT`, write to a
  documented single `JobPhase.PROCESS` stand-in) and is gated by the
  SDK's own real `evaluate_job()` - denied whenever the cell is not
  READY or the machine is not IDLE, except abort, which is always
  forwarded. An optional evidence payload is checked against the
  adapter's own `evidenceSchema` via a new small, dependency-free JSON
  Schema subset validator (`validate_against_json_schema_subset()` in
  `schema.py`) and folds into the final decision. `hydra-umc-sdk` ships
  as a new, optional `[sdk]` extra (git dependency, same pattern every
  bridge project already uses) - the core stays dependency-free.
- **`certification.py` + `certify` / `certifications` (Delivery 4,
  [P1][HARDWARE])** - the real, honest software half of "certify
  adapters one at a time; no universal global label, every profile keeps
  its own evidence": a real, append-only, one-file-per-record
  certification log, refusing to record a certification unless the
  manifest is structurally valid AND the supplied evidence actually
  matches that adapter's own `evidenceSchema`. This module explicitly
  does NOT talk to a real serial port/OPC-UA endpoint/MQTT broker to
  independently confirm the evidence came from the named machine - that
  automated hardware verification genuinely needs the real hardware this
  delivery is tagged `[HARDWARE]` for, which this development machine
  does not have; producing honest evidence stays the human certifier's
  own responsibility.
- 36 new tests (58 total) - `registry.py`/`catalog_server.py` against
  real fixture files and a real `http.server` on a real ephemeral port;
  `sdk_gate.py` against the real, installed `hydra-umc-sdk` package
  (skipped, never faked, if it is not installed); `certification.py`
  against a real temp directory.

## [0.0.1] - Delivery 1: schema + CLI validate + fixtures

First real scaffolding version - Delivery 1 of the 4-delivery plan from
a recommended-new-project proposal made on code review
("Esquema JSON, CLI validate y diez fixtures (sin red,
sin hardware)"). This version touches no network, no hardware, and no
real machine - it only validates the structure of an adapter-manifest
file already on disk.

- **`schema.py`** - a real, hand-written structural validator (no
  `jsonschema` dependency) for an explicit "CONTRATO MINIMO
  DE ADAPTADOR" - all 13 top-level fields, plus the capability shape
  (`name`/`mode`/`risk`/`requiredPermission`/`requiredCellState`/
  `requiresHumanConfirmation`/`timeoutMs`). Enforces the proposal's own
  non-negotiable rule as a real, tested check: a `write`/`abort`
  capability is rejected unless it ALSO declares risk, requiredPermission,
  requiredCellState, requiresHumanConfirmation and timeoutMs.
  `authenticationRef` must be a reference (`env:`/`secret-store:`/
  `vault:`/`none:`) - a literal secret value is rejected, never accepted
  and silently trusted.
- **`cli.py`** - `hydra-umc-connector-hub validate <file> [<file> ...]`.
  Reports every real error for every file given, not just the first one
  found; a distinct message for "file could not be parsed as JSON" vs.
  "file parsed but is structurally invalid".
- **Ten real fixtures** under `fixtures/`, one per already-existing real
  bridge/protocol project in this ecosystem (`industrial-opcua` ->
  HYDRA-UMC-OPCUA-SERVER, `industrial-mqtt` -> HYDRA-UMC-MQTT-BROKER,
  `manufacturing-mtconnect` -> HYDRA-UMC-MTCONNECT-ADAPTER, `cnc-grbl` ->
  HYDRA-UMC-BRIDGE-CNC, `laser-safety` -> HYDRA-UMC-BRIDGE-LASER,
  `pnp-openpnp` -> HYDRA-UMC-BRIDGE-OPENPNP, `printer-moonraker` ->
  HYDRA-UMC-BRIDGE-PRINTER3D, `robotics-ros2` -> HYDRA-UMC-BRIDGE-ROS2,
  `mobile-vda5050` -> HYDRA-UMC-BRIDGE-AMR, `uav-mavlink` ->
  HYDRA-UMC-BRIDGE-UAV) plus five real invalid fixtures under
  `fixtures/invalid/`, each constructed to demonstrate one specific real
  rejection reason.
- 22 real tests across `schema.py` and `cli.py` - every real fixture
  (valid and invalid) is exercised against the actual validator and the
  actual CLI, never a synthetic stand-in.
