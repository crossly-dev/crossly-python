#!/usr/bin/env node
/**
 * Finish one generated Python package after assemble.mjs: the package metadata the 5.4.0 template gets wrong.
 *
 *   node codegen/integrations/extras/python/finish.mjs <seller|buyer>      (run by codegen/ci/check-python.sh)
 *
 * The template's setup.py says "Author: OpenAPI Generator community <team@openapitools.org>", has an empty url and
 * uses the spec's description (HTML entities, a `# noqa: E501`) as an RST long description, which PyPI refuses
 * to render. This rewrites:
 *
 *   1. README.md: the short PyPI page (what Crossly is, install, first call, links). The generator's README, the
 *      endpoint and model index, moves to docs/README.md with its `docs/` links made relative to it.
 *   2. setup.py: keeps the generated NAME, VERSION and REQUIRES; everything else (author, urls, license, Markdown
 *      long description read from README.md, classifiers, keywords, python_requires) is Crossly's.
 *
 * `twine check --strict` on the built files (the package step) is what proves the result renders.
 * Idempotent: ci.yml runs it again over the committed tree and must find nothing to change.
 */
import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { basename, join, resolve } from 'node:path';

const dir = resolve(process.argv[2] ?? '');
const side = basename(dir);
const setupPy = join(dir, 'setup.py');
if (!['seller', 'buyer'].includes(side) || !existsSync(setupPy)) {
  console.error(`finish.mjs: ${dir} is not a generated Python client (seller/ or buyer/ with a setup.py)`);
  process.exit(2);
}

const REPO_URL = 'https://github.com/crossly-dev/crossly-python';
const MARKER = '<!-- Written by codegen/integrations/extras/python/finish.mjs -->';
const write = (file, text) => {
  const changed = !existsSync(file) || readFileSync(file, 'utf8') !== text;
  if (changed) {
    mkdirSync(resolve(file, '..'), { recursive: true });
    writeFileSync(file, text);
  }
  return changed;
};

const src = readFileSync(setupPy, 'utf8');
const pick = (re, what) => {
  const m = src.match(re);
  if (!m) {
    console.error(`finish.mjs: no ${what} in ${setupPy} (did the generator's setup.py change?)`);
    process.exit(1);
  }
  return m[1];
};
const name = pick(/^NAME = "([^"]+)"/m, 'NAME');
const version = pick(/^VERSION = "([^"]+)"/m, 'VERSION');
const requires = pick(/^REQUIRES = \[([\s\S]*?)\]/m, 'REQUIRES')
  .split('\n')
  .map((l) => l.trim().replace(/,$/, ''))
  .filter(Boolean);
const pkg = name.replace(/-/g, '_');

const S = {
  seller: {
    summary: 'Official Python client for the Crossly seller API: listings, crossposting, orders, inventory, webhooks.',
    what: [
      '[Crossly](https://crossly.net) is a crosslisting platform for resellers: list an item once and sell it on eBay,',
      'Poshmark, Mercari, Depop, Etsy, Shopify and more, with sales, delists and inventory kept in sync across every',
      'marketplace. This package is the official client for the **seller** API: listings, crossposting, orders,',
      'inventory, analytics and signed webhooks.',
    ],
    credential:
      'It authenticates with a Personal Access Token (`crossly_pat_…`, Crossly → Settings → API & developers → Personal access tokens) or a seller OAuth token.',
    call: [
      'import os',
      'from crossly.client import Crossly',
      '',
      'crossly = Crossly(os.environ["CROSSLY_TOKEN"])  # crossly_pat_…',
      'page = crossly.listings.list_listings(page=1, limit=25)',
      'for item in page.data:',
      '    print(item.id, item.title, item.status)',
    ],
    other:
      'Shopping on Crossly instead (cart, orders, wishlists, offers)? Use [`crossly-buyer`](https://pypi.org/project/crossly-buyer/).',
  },
  buyer: {
    summary: 'Official Python client for the Crossly buyer API: cart, orders, wishlists, offers, cashback.',
    what: [
      '[Crossly](https://crossly.net) is a crosslisting platform for resellers and a marketplace for their buyers.',
      'This package is the official client for the **buyer** API: cart, checkout, orders, wishlists, offers and',
      'cashback, acting for a signed-in Crossly shopper.',
    ],
    credential:
      'It authenticates with a buyer OAuth token (`crossly_oat_…`) with `buyer:*` scopes. A seller Personal Access Token is refused by this API.',
    call: [
      'import os',
      'from crossly_buyer.client import Crossly',
      '',
      'crossly = Crossly(os.environ["CROSSLY_BUYER_TOKEN"])  # crossly_oat_…',
      'orders = crossly.buyer.list_buyer_orders()',
      'for order in orders.data:',
      '    print(order.id, order.status)',
    ],
    other: 'Selling on Crossly (listings, crossposting, orders)? Use [`crossly`](https://pypi.org/project/crossly/).',
  },
}[side];

const readme = [
  MARKER,
  `# ${name}`,
  '',
  ...S.what,
  '',
  '## Install',
  '',
  '```sh',
  `pip install ${name}`,
  '```',
  '',
  `Python 3.8 or newer. ${S.credential}`,
  '',
  '## First call',
  '',
  '```python',
  ...S.call,
  '```',
  '',
  `\`crossly.<area>\` is the generated \`${pkg}.api.<area>_api\` class bound to one configured client, with retries`,
  '(honouring `Retry-After`), an `Idempotency-Key` on every write, pagination helpers (`iter_items`, `iter_pages`)',
  `and typed errors (\`${pkg}.client.CrosslyError\`). The webhook verifier ships as \`${pkg}.webhooks.verify_webhook\`,`,
  `with Flask, Django and FastAPI helpers in \`${pkg}.frameworks\`.`,
  '',
  S.other,
  '',
  '## Links',
  '',
  '- Create a free Crossly account: https://crossly.net/register',
  '- API quickstart: https://crossly.net/docs/api-quickstart',
  '- SDK guide: https://crossly.net/docs/api-sdks',
  `- Every endpoint and model: ${REPO_URL}/blob/main/${side}/docs/README.md`,
  `- Source, changelog and issues: ${REPO_URL}`,
  '',
  'MIT licensed. Generated from the public Crossly OpenAPI spec and released automatically, with signed build provenance.',
  '',
].join('\n');

// 1. README: move the generator's index aside first (only when README.md is still the generator's).
const readmePath = join(dir, 'README.md');
const current = existsSync(readmePath) ? readFileSync(readmePath, 'utf8') : '';
let movedIndex = false;
if (current && !current.startsWith(MARKER)) {
  movedIndex = write(join(dir, 'docs', 'README.md'), current.replace(/\]\(docs\//g, ']('));
}
const readmeChanged = write(readmePath, readme);

// 2. setup.py.
const py = (s) => JSON.stringify(s);
const setup = `# Written by codegen/integrations/extras/python/finish.mjs (the Crossly monorepo's tools/sdk-repo): NAME, VERSION
# and REQUIRES come from the generator, the rest is Crossly's package metadata.
from pathlib import Path

from setuptools import setup, find_packages  # noqa: H301

NAME = "${name}"
VERSION = "${version}"

REQUIRES = [
${requires.map((r) => `  ${r},`).join('\n')}
]

setup(
    name=NAME,
    version=VERSION,
    description=${py(S.summary)},
    long_description=(Path(__file__).parent / "README.md").read_text(encoding="utf-8"),
    long_description_content_type="text/markdown",
    author="Crossly",
    author_email="support@crossly.net",
    url="https://crossly.net",
    project_urls={
        "Documentation": "https://crossly.net/docs/api-quickstart",
        "API reference": "https://crossly.readthedocs.io/",
        "Source": "${REPO_URL}",
        "Issues": "${REPO_URL}/issues",
        "Changelog": "${REPO_URL}/blob/main/CHANGELOG.md",
        "Sign up": "https://crossly.net/register",
    },
    license="MIT",
    license_files=["LICENSE"],
    keywords=["crossly", "crosslisting", "reselling", "ebay", "poshmark", "mercari", "depop", "sdk", "api"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3 :: Only",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Office/Business",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=REQUIRES,
    packages=find_packages(exclude=["test", "tests"]),
    include_package_data=True,
)
`;
const setupChanged = write(setupPy, setup);

// 3. LICENSE in the sdist: each package builds from seller/ or buyer/, so setuptools never sees the repo-root LICENSE.
// conda-forge (and other repackagers) require the license text inside the source archive.
const rootLicense = join(dir, '..', 'LICENSE');
if (!existsSync(rootLicense)) {
  console.error(`finish.mjs: no LICENSE at ${rootLicense}`);
  process.exit(1);
}
copyFileSync(rootLicense, join(dir, 'LICENSE'));
const manifest = join(dir, 'MANIFEST.in');
const manifestText = existsSync(manifest) ? readFileSync(manifest, 'utf8') : '';
if (!/^include LICENSE$/m.test(manifestText)) {
  const sep = manifestText && !manifestText.endsWith('\n') ? '\n' : '';
  writeFileSync(manifest, `${manifestText}${sep}include LICENSE\n`);
}

console.log(
  `finish ${side}: ${name} ${version}, README ${readmeChanged ? 'written' : 'unchanged'}${movedIndex ? ' (index -> docs/README.md)' : ''}, setup.py ${setupChanged ? 'written' : 'unchanged'}`,
);
