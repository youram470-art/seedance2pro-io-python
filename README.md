# seedance2pro-io

Python metadata package for [seedance2pro.io](https://seedance2pro.io).

`seedance2pro-io` provides importable metadata for the Seedance 2 Pro website.
It is useful for scripts that need to reference the production URL, blog content
directory, or Next.js app path while working with the site.

## Installation

```bash
pip install seedance2pro-io
```

## Usage

```python
from seedance2pro_io import HOMEPAGE, get_site_info, hello

print(hello())
print(HOMEPAGE)
print(get_site_info())
```

## Site Metadata

- Website: https://seedance2pro.io
- Local repository: `/Users/mac/Documents/code/seedance2_new`
- Content path: `content/blog`
- Next.js app path: `src/app`
- Source: https://github.com/youram470-art/seedance2pro-io-python

## License

MIT
