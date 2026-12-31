# SafeKit website – English Markdown copy (for Copilot / AI assistants)

This folder is a Markdown copy of the public website https://safekit.eviden.com (English pages only).
Copy date: see the modification date of this folder.

## How to use it

1. **Start with `llms.txt`.** It lists every page with its title, its main topics
   (the H2 sections of the page) and, for comparison pages, a `Compared with:` line
   naming the products the page compares SafeKit with.
2. Pick the relevant pages from `llms.txt`, then open them (`<section>/<page>/index.md`).
   Answer from the page content, not from the title alone.
3. Cite each page by its public URL: `https://safekit.eviden.com/<section>/<page>/`
   (the folder path of the `index.md` file, without `index.md`).

## Structure

| Folder | Content |
|---|---|
| `product/` | What SafeKit is, differentiators, limitations |
| `use-cases/` | Industries and customer cases (VMS, access control, BMS, SCADA, ATC, edge, OEM) |
| `solutions/` | One page per application or platform (Windows, Linux, databases, VMs, containers, cloud, vendor partners) |
| `architectures/` | Mirror cluster (replication + failover), farm cluster (load balancing), web console |
| `best-practises/` | Concepts and comparisons with other HA products (replication, shared-nothing, VM HA, NLB, HADR, RPO/RTO…) |
| `quick-install/` | Installation guides per module |
| `resources/`, `training/`, `downloads/` | Trial, RFI/RFP reference, support, training videos, user guide, release notes |
| `safekit-pricing/` | Pricing |

## Rules

- This is a copy of public marketing and technical content. Prices, versions and
  supported platforms may change: the live website is the reference.
- Competitor information on the comparison pages is taken from each vendor's public
  documentation; quote it as such.
- Do not use the `.zip` file next to this folder: it holds the same content and is
  not searchable.
