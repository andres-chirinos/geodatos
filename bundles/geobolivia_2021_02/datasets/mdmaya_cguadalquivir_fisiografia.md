---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Fisiografia, Bolivia"
description: "Muestra la georreferenciación e información de unidades fisiográficas del Plan Director de la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_Fisiografia"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CGuadalquivir_Fisiografia)"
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
      es: "Plan Director de la Cuenca Río Guadalquivir - Fisiografia, Bolivia"
    alt_label:
      - "mdmaya:CGuadalquivir_Fisiografia"
      - "geobolivia_mdmaya.CGuadalquivir_Fisiografia"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CGuadalquivir_Fisiografia/mdmaya:CGuadalquivir_Fisiografia.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 595328
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director de la Cuenca Río Guadalquivir - Fisiografia, Bolivia

Muestra la georreferenciación e información de unidades fisiográficas del Plan Director de la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CGuadalquivir_Fisiografia`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CGuadalquivir_Fisiografia`](https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_Fisiografia)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CGuadalquivir_Fisiografia) (`https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_Fisiografia`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
