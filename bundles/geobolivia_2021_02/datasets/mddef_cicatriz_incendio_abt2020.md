---
type: "Dataset"
title: "Cicatrices de Incendio Bolivia 2020, ABT"
description: "Se muestra las cicatrices producto de incendios en el territorio Boliviano, la cobertura fue proporcionada por la Autoridad y Fiscalización y Control Social de Bosques y Tierra (ABT). Información obtenida del Viceministerio de Defensa Civil a fecha 7 octubre del 2020"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddef.Cicatriz_Incendio_ABT2020"
    title: "Ítem archivado en Archive.org (mddef.Cicatriz_Incendio_ABT2020)"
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
      es: "Cicatrices de Incendio Bolivia 2020, ABT"
    alt_label:
      - "mddef:Cicatriz_Incendio_ABT2020"
      - "mddef.Cicatriz_Incendio_ABT2020"
  distributions:
    - ref: "https://archive.org/download/mddef.Cicatriz_Incendio_ABT2020/mddef:Cicatriz_Incendio_ABT2020.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 83745946
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cicatrices de Incendio Bolivia 2020, ABT

Se muestra las cicatrices producto de incendios en el territorio Boliviano,  la cobertura fue proporcionada por la Autoridad y Fiscalización y Control Social de Bosques y Tierra (ABT). Información obtenida del Viceministerio de Defensa Civil a fecha 7 octubre del 2020

## Ficha técnica

- **Capa original:** `mddef:Cicatriz_Incendio_ABT2020`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddef.Cicatriz_Incendio_ABT2020`](https://archive.org/details/mddef.Cicatriz_Incendio_ABT2020)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddef.Cicatriz_Incendio_ABT2020) (`https://archive.org/details/mddef.Cicatriz_Incendio_ABT2020`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
