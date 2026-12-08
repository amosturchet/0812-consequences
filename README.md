# Consequences of the December 2026 announcement

A Quarto catalogue of conditional implications. Each file in [results](results/)
provides one entry. The build generates the list and the clickable dependency
graph from those files.

## Contributing

Open a pull request from a fork. For a small addition, use **Add file** on GitHub
in `results/` and borrow the format from an existing result. Use one file per
statement. The lowercase, hyphenated filename gives the entry its permanent URL
fragment.

1. State the conclusion precisely. In the text, identify extra hypotheses such
   as the base field, uniformity, or effectivity.
2. In `depends`, list the filenames without `.md` of the hypotheses used together.
   Use `[]` for a new announced hypothesis. If a conclusion has several proofs,
   record one route and describe the alternatives in prose.
3. Give a short deduction or cite a precise theorem in `reference` and `url`.
   For an announced hypothesis, link the announcement or the relevant release
   and say which version of its statement the catalogue uses.

The `Validate and render` check reports malformed entries, missing dependencies,
duplicate dependencies and cycles. Its `html-preview` artifact contains the
rendered HTML. Mathematical review happens in the pull request.

## Preview locally

Install Python 3.11 or later and Quarto (the workflow uses Quarto 1.10.18).
Run `python3 scripts/catalog.py` followed by `quarto render` and open
`_site/index.html`. Run `quarto preview` to serve the page locally. After
editing a file in `results/`, rerun `python3 scripts/catalog.py` to regenerate
the catalogue.

## Publishing

GitHub Pages serves the catalogue at
[amosturchet.github.io/0812-consequences/](https://amosturchet.github.io/0812-consequences/).
Pull requests build a review artifact and must pass **Validate and render**.
The repository owner reviews and merges contributions, and GitHub Actions
publishes each update to `main`. The homepage has its own deployment.
