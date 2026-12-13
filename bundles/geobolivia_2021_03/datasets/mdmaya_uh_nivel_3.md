---
type: "Dataset"
title: "Cuencas Hidrograficas - Nivel 3"
description: "Limite de cuencas hidrográficas 2010 - MMAyA"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.UH_Nivel_3"
    title: "Ítem archivado en Archive.org (mdmaya.UH_Nivel_3)"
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
      es: "Cuencas Hidrograficas - Nivel 3"
    alt_label:
      - "mdmaya:UH_Nivel_3"
      - "mdmaya.UH_Nivel_3"
  distributions:
    - ref: "https://archive.org/download/mdmaya.UH_Nivel_3/mdmaya:UH_Nivel_3.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31485488
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuencas Hidrograficas - Nivel 3

Limite de cuencas hidrográficas 2010 - MMAyA

## Ficha técnica

- **Capa original:** `mdmaya:UH_Nivel_3`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.UH_Nivel_3`](https://archive.org/details/mdmaya.UH_Nivel_3)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.UH_Nivel_3) (`https://archive.org/details/mdmaya.UH_Nivel_3`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
