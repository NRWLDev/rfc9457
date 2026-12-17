# Changelog

## v0.5.0 - 2026-12-17

### Bug fixes

- Support pickling keyword-built problems and harden marshal and openapi examples [#30](https://github.com/NRWLDev/rfc9457/issues/30) [[24eb146](https://github.com/NRWLDev/rfc9457/commit/24eb1460ce4430f726afdb5c3c15ee56db5108fe)]

### Features and Improvements

- Add generic_error_responses openapi helper for default 4XX/5XX responses [#32](https://github.com/NRWLDev/rfc9457/issues/32) [[945613a](https://github.com/NRWLDev/rfc9457/commit/945613abe285744ec9f67ef1c44211c032e6239e)]
- **Breaking** Generate acronym-aware problem types, accept Mapping headers and reject reserved extras [#31](https://github.com/NRWLDev/rfc9457/issues/31) [[cda81bd](https://github.com/NRWLDev/rfc9457/commit/cda81bddf932b147b71992602c882d28d4f2b13a)]
- **Breaking** Drop support for Python 3.10 [[1c1717a](https://github.com/NRWLDev/rfc9457/commit/1c1717a043fcd2de121b5ea3a24448e55235ec13)]

### Miscellaneous

- Drop redundant ruff ignores and annotate extra problem members [[3729e32](https://github.com/NRWLDev/rfc9457/commit/3729e323febf0889e80d92f1744f87c62cbfb5c1)]
- Align ruff versions and drop preview formatting [[86ffb96](https://github.com/NRWLDev/rfc9457/commit/86ffb96e566fe0dd248c9dfa991b60224f2cf96f)]
- Migrate changelog generation from changelog-gen to git-cliff [[366da55](https://github.com/NRWLDev/rfc9457/commit/366da554c8dc7144814706cbfe834bf0ec5503ac)]
- Move dev dependencies to a dependency group [[0214735](https://github.com/NRWLDev/rfc9457/commit/021473575934f323393d92005d8c4070218a0df6)]
- Migrate from pre-commit to prek [[cf34896](https://github.com/NRWLDev/rfc9457/commit/cf348960c5fc711b4bbae9f4fd6240611e047474)]
- Upgrade ty to 1.x and use the astral ty pre-commit hook [[78e5303](https://github.com/NRWLDev/rfc9457/commit/78e5303b93479a5eeb104af944c730e5d58ea5eb)]
- Drop macOS from most test matrices and cancel superseded runs [[08c6cb7](https://github.com/NRWLDev/rfc9457/commit/08c6cb755ea0406ee85110a3dc71a0689ed6d307)]
- Set up Python 3.10 instead of 3.9 in workflows [[3efa089](https://github.com/NRWLDev/rfc9457/commit/3efa089256e962163e7c5d04e5a7269c74800b45)]
- Add explicit test for empty string and null uri. [[b99ca48](https://github.com/NRWLDev/rfc9457/commit/b99ca48440b1bb10addedbc095a524f3f95b41a3)]
- Add ty pre-commit [[082de9c](https://github.com/NRWLDev/rfc9457/commit/082de9cbaacc1e8b88cb7b1f2ef503204f764cd8)]
- Add type checking to style pipeline [[9e271a5](https://github.com/NRWLDev/rfc9457/commit/9e271a504d0972fe8e158ecaf561c13f995b582b)]

## v0.4.1 - 2026-02-10

### Miscellaneous

- Simplify type hint restrictions. [[3627b19](https://github.com/NRWLDev/rfc9457/commit/3627b19d3024e30b68fb25fc91160b178d3dd422)]
- Add latest python to test matrix [[ee21924](https://github.com/NRWLDev/rfc9457/commit/ee21924928bc07f3ea8c6096aaddecf2f7186b68)]

## v0.4.0 - 2026-01-07

### Features and Improvements

- **Breaking** Drop support for py3.9, past EOL support. [[c76e08b](https://github.com/NRWLDev/rfc9457/commit/c76e08b96e2dc4fccc9c8f3acd0e47884afd7071)]
- Lift restriction of multidict version [[f4c57b4](https://github.com/NRWLDev/rfc9457/commit/f4c57b4dd4e0eb992fb70fd8be98331838ac85b5)]

## v0.3.6 - 2025-06-17

### Miscellaneous

- Update workflow configuration for uv publish. [[5220f53](https://github.com/NRWLDev/rfc9457/commit/5220f5301e05b848eb3b20cf4422737a579969d1)]

## v0.3.5 - 2025-06-17

### Miscellaneous

- Replace twine with `uv publish`. [[d227421](https://github.com/NRWLDev/rfc9457/commit/d2274212ebd4902a87ec3772e8689b31c199642d)]

## v0.3.4 - 2025-05-19

### Features and Improvements

- Add support for component and response generation in dependent libraries. [#17](https://github.com/NRWLDev/rfc9457/issues/17) [[6f3bdfc](https://github.com/NRWLDev/rfc9457/commit/6f3bdfc05905e3355be567e1d99713ac3e5d4389)]

## v0.3.3 - 2025-05-05

### Bug fixes

## v0.3.2 - 2025-02-17

### Bug fixes

- Drop legacy code support. [[118ef18](https://github.com/NRWLDev/rfc9457/commit/118ef18fe39496c891e3e62d09ff43ddf2057237)]

## v0.3.1 - 2024-11-14

### Bug fixes

- Restore optional fields to marshal. [[104b97a](https://github.com/NRWLDev/rfc9457/commit/104b97a79ca7c746655d6699f4961dad4a4da420)]

## v0.3.0 - 2024-11-14

### Bug fixes

- **Breaking** Remove deprecated strip_debug flags. [#14](https://github.com/NRWLDev/rfc9457/issues/14) [[6aad339](https://github.com/NRWLDev/rfc9457/commit/6aad339a510e275f8c47104c18511439f7c8439b)]

## v0.2.3 - 2024-10-01

### Miscellaneous

- Add in deprecation warning for removal of strip_debug flag. [#15](https://github.com/NRWLDev/rfc9457/issues/15) [[db72fe7](https://github.com/NRWLDev/rfc9457/commit/db72fe7c8b37280b5ed71b720d02ba017ef1bac9)]

## v0.2.2 - 2024-09-09

### Miscellaneous

- Add classifiers to package metadata [[b05f824](https://github.com/NRWLDev/rfc9457/commit/b05f8243e6a72b0fda3bd33655b1a9c6006905b6)]

## v0.2.1 - 2024-09-09

### Features and Improvements

- Migrate from poetry to uv for dependency management and build tooling. [[80c160b](https://github.com/NRWLDev/rfc9457/commit/80c160ba3e40466e808ae4fc1a7f64ba2d4db081)]

## v0.2.0 - 2024-09-03

### Features and Improvements

- **Breaking** Remove type_base_url support. [[c66c0c1](https://github.com/NRWLDev/rfc9457/commit/c66c0c188a9644fa93c0a8cd49a0db20b95e2646)]

### Miscellaneous

- Update changelog and associated configuration [[673ee7f](https://github.com/NRWLDev/rfc9457/commit/673ee7f28e34958b1e9cddf32421a4ffbf7b3598)]

## v0.1.1 - 2024-08-29

### Features and Improvements

- Add `strict` mode for marshal, enforce use of uri and default to `about:blank` for type. [#11](https://github.com/NRWLDev/rfc9457/issues/11) [[2f7420b](https://github.com/NRWLDev/rfc9457/commit/2f7420bfbbdfd7e9a05988eb9dbdc174b8add6f6)]
- Add `uri` param to `marshall` and deprecate `type_base_url`. [#6](https://github.com/NRWLDev/rfc9457/issues/6) [[eef42ea](https://github.com/NRWLDev/rfc9457/commit/eef42eac3b09d3782de27a280bd7f7f2b7645e1f)] [@dmyersturnbull](https://github.com/dmyersturnbull)

### Miscellaneous

- Update changelog dependency [[92faf65](https://github.com/NRWLDev/rfc9457/commit/92faf657f7e9b1f5ca0aa7ff31054e58752f1c0f)]

## v0.1.0 - 2024-07-23

### Bug fixes

- **Breaking** Correctly match the RFC9457 spec with detail not details. [#8](https://github.com/NRWLDev/rfc9457/issues/8) [[59a3325](https://github.com/NRWLDev/rfc9457/commit/59a33254386ec677209945871f0182914c403dd7)]

### Miscellaneous

- Update changelog-gen dependency [[b4a897f](https://github.com/NRWLDev/rfc9457/commit/b4a897fbaaf6da55e181485ea294fdc62adf1b06)]

## v0.0.11 - 2024-06-28

- Update README with details of libraries making use of code.

## v0.0.10 - 2024-05-31

### Features and Improvements

- Add support for type base urls on marshal. [#6](https://github.com/NRWLDev/rfc9457/issues/6) [[8b50ee0](https://github.com/NRWLDev/rfc9457/commit/8b50ee02c5b8bde6aee96c5d6e7ccf580fca04d7)]

## v0.0.9 - 2024-05-31

### Features and Improvements

- Add support for Redirect base class with explicit location argument. [#3](https://github.com/NRWLDev/rfc9457/issues/3) [[e805089](https://github.com/NRWLDev/rfc9457/commit/e80508967109c216a17b1bb17b91c9d0dce581d2)]

## v0.0.8 - 2024-05-24

### Bug fixes

- Add in py.typed file so mypy/pyright acknowledge type hints. [#4](https://github.com/NRWLDev/rfc9457/issues/4) [[8ce87c1](https://github.com/NRWLDev/rfc9457/commit/8ce87c14f37d28e830b8a9e4c3c5092148fe2a4a)]

## v0.0.7 - 2024-05-23

### Features and Improvements

- Support headers as a first class attribute. [#1](https://github.com/NRWLDev/rfc9457/issues/1) [[a6e1bc2](https://github.com/NRWLDev/rfc9457/commit/a6e1bc245c884ff5ab0d40b821bab94b107cc9ca)]

## v0.0.6 - 2024-05-22

### Bug fixes

- Revert to old __str__ method, and introduce __repr__ including details [[e7b7c24](https://github.com/NRWLDev/rfc9457/commit/e7b7c247652acd6e46fe87207e610e4f1d518146)]

## v0.0.5 - 2024-05-21

### Bug fixes

- Don't call super, end the chain at Problem base class. [[c2c63c4](https://github.com/NRWLDev/rfc9457/commit/c2c63c45538c41cd7c835ae7129feb6465b669d3)]

## v0.0.4 - 2024-05-17

### Bug fixes

- Store status as status_code attribute to work around sentry implementation for sentry_sdk.

## v0.0.3 - 2024-05-16

### Bug fixes

- Provide overridable cls tuple `__mandatory__` to determine which keys get kept when stripping debug. [[a339dbc](https://github.com/NRWLDev/rfc9457/commit/a339dbc882e2ebc467728444933f9e33999684a3)]

## v0.0.2 - 2024-05-16

### Bug fixes

- Extract error to type helper function from class. [[f4b1605](https://github.com/NRWLDev/rfc9457/commit/f4b160543c9e13ed2bcfdd5411dc3492d3b4b63e)]

## v0.0.1 - 2024-05-16

### Features and Improvements

- Implement Problem baseclass from fastapi-problem library. [[23bdc33](https://github.com/NRWLDev/rfc9457/commit/23bdc33e70d542ae134b76cc2b07e0b389df600b)]
