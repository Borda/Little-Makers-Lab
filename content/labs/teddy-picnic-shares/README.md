# 🧸 Teddy bear picnic

## 🔍 Trial design

The child deals eight blocks, the pretend cakes, to two, three and then four soft toys, one block to each toy in every round. Dealing stops when the pile no longer has a block for everyone. The card fits ages 4–9 because the child only sits toys down, deals and draws dots. An adult counts out the blocks and stays nearby.

With two toys, four rounds use all eight blocks. With three toys, two rounds use six and two blocks stay in the pile. A fourth toy takes those two, so each share stays at two and nothing is left. That surprise is the reason for the third row. The first challenge hides one block, so four toys leave three of seven. The older challenge shares seven and then five blocks among three toys, which leaves one and two. The simpler start shares two and then three blocks between two toys, which leaves none and one. The explanation picture shows five blocks and two toys, a case the main test does not use.

Use blocks with sides of about 5 cm, or rolled pairs of socks, so that none fits wholly into a mouth. Everything comes from home and returns there, so the estimated cost is CZK 0. Setting up takes about 3 minutes, the guesses 2 and the three deals with drawing about 10.

A family trial still needs to show whether a child aged four stops at the last full round without a reminder. The adult box therefore says to take back a round that does not reach everyone.

## 📐 Geometry

Run `make model teddy-picnic-shares` from the repository root. The model checks that four 5 cm blocks fit in the 15 cm well of a 20 cm plate, that toys, plates and the pile do not overlap, and that dealing eight blocks gives equal shares for two, three and four toys and that the leftovers change.

## 🔬 Checked science

- Objects that are left after making as many equal groups as possible are called the remainder.[^1]
- Dealing one block to each toy in every round keeps the shares equal: unable to verify, no source from the allowed kinds was fetched for it. It follows from counting, and the model script repeats the deal.

## 📝 Changelog

- **v1.1** — Clarify the explanation. Redraw the walkthrough.
- **v1.0** — Introduce *Teddy bear picnic* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [1.5 Divide Whole Numbers, Prealgebra 2e, OpenStax](https://openstax.org/books/prealgebra-2e/pages/1-5-divide-whole-numbers): "We call the 4 cookies that are left over the remainder". Fetched 2026-12-24.
