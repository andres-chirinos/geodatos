---
type: "Dataset"
title: "Redes de Salud 2016"
description: "Localiza las principales redes de salud que se hallan vigentes en Bolivia, actualizados a 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_msyd.redsalud2016"
    title: "Ítem archivado en Archive.org (geobolivia_msyd.redsalud2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Redes de Salud 2016"
    alt_label:
      - "msyd:redsalud2016"
      - "geobolivia_msyd.redsalud2016"
  distributions:
    - ref: "https://archive.org/download/geobolivia_msyd.redsalud2016/msyd:redsalud2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12648417
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Redes de Salud 2016

Localiza las principales redes de salud que se hallan vigentes en Bolivia, actualizados a 2016.

## Ficha técnica

- **Capa original:** `msyd:redsalud2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_msyd.redsalud2016`](https://archive.org/details/geobolivia_msyd.redsalud2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_msyd.redsalud2016) (`https://archive.org/details/geobolivia_msyd.redsalud2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
