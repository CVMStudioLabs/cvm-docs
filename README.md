# CVM documentation site

The SDK keeps the source manuals beside the features they document.
This repository builds the public manual and C API reference from a
clean SDK checkout. Downloadable applications retain their offline help.

Install Doxygen and Python 3. From here run
`python3 build.py ../cvm` and `python3 -m http.server --directory site`.
Open [the local preview](http://localhost:8000/). Use a clean SDK checkout
because Doxygen reads the source directories recursively.

The Pages workflow checks each pull request and deploys the development
manual from main. Use Run workflow after SDK changes to refresh the site.
Only generated HTML is deployed. The site is independent of binary releases.
