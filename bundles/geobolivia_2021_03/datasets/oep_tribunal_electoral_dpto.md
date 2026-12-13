---
type: "Dataset"
title: "Tribunales Electorales Departamentales Bolivia, 2019"
description: "Localiza los 9 Tribunales Electorales Departamentales en el Territorio Nacional, que son el máximo nivel y autoridad del Órgano Electoral Plurinacional. Información obtenida de la web del Órgano Electoral Plurinacional de Bolivia a mayo 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_oep.Tribunal_Electoral_Dpto"
    title: "Ítem archivado en Archive.org (geobolivia_oep.Tribunal_Electoral_Dpto)"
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
      es: "Tribunales Electorales Departamentales Bolivia, 2019"
    alt_label:
      - "oep:Tribunal_Electoral_Dpto"
      - "geobolivia_oep.Tribunal_Electoral_Dpto"
  distributions:
    - ref: "https://archive.org/download/geobolivia_oep.Tribunal_Electoral_Dpto/oep:Tribunal_Electoral_Dpto.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2988
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Tribunales Electorales Departamentales Bolivia, 2019

Localiza los 9 Tribunales Electorales Departamentales en el Territorio Nacional, que son el máximo nivel y autoridad del Órgano Electoral Plurinacional. Información obtenida de la web del Órgano Electoral Plurinacional de Bolivia a mayo 2019.

## Ficha técnica

- **Capa original:** `oep:Tribunal_Electoral_Dpto`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_oep.Tribunal_Electoral_Dpto`](https://archive.org/details/geobolivia_oep.Tribunal_Electoral_Dpto)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_oep.Tribunal_Electoral_Dpto) (`https://archive.org/details/geobolivia_oep.Tribunal_Electoral_Dpto`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
