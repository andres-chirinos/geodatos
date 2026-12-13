---
type: "Dataset"
title: "Censo Nacional Agropecuario 2013, Bolivia"
description: "Muestra a nivel de comunidades información del Censo Nacional Agropecuario realizado por el INE, los temas son; agrícola, cría de ganado o aves, recursos forestales, recolección o extracción de especies maderables y no maderables, caza y pesca. Información obtenida Viceministerio de Defensa Civil e…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddef.Comunidades_cna_2013"
    title: "Ítem archivado en Archive.org (mddef.Comunidades_cna_2013)"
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
      es: "Censo Nacional Agropecuario 2013, Bolivia"
    alt_label:
      - "mddef:Comunidades_cna_2013"
      - "mddef.Comunidades_cna_2013"
  distributions:
    - ref: "https://archive.org/download/mddef.Comunidades_cna_2013/mddef:Comunidades_cna_2013.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57994637
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Censo Nacional Agropecuario 2013, Bolivia

Muestra a nivel de comunidades información del Censo Nacional Agropecuario realizado por el INE, los  temas son; agrícola, cría de ganado o aves, recursos forestales, recolección o extracción de especies maderables y no maderables, caza y pesca. Información obtenida Viceministerio de Defensa Civil el 29 de agosto del 2020.

## Ficha técnica

- **Capa original:** `mddef:Comunidades_cna_2013`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddef.Comunidades_cna_2013`](https://archive.org/details/mddef.Comunidades_cna_2013)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddef.Comunidades_cna_2013) (`https://archive.org/details/mddef.Comunidades_cna_2013`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
