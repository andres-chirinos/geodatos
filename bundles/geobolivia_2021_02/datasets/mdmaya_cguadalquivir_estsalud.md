---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Salud, Bolivia"
description: "Muestra la ubicación de Centros de Salud ubicados en el área del Plan Director de la Cuenca del Río Guadalquivir. Diferencia entre postas de primer nivel, centros de segundo nivel y hospitales de tercer nivel. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_EstSalud"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CGuadalquivir_EstSalud)"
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
      es: "Plan Director de la Cuenca Río Guadalquivir - Salud, Bolivia"
    alt_label:
      - "mdmaya:CGuadalquivir_EstSalud"
      - "geobolivia_mdmaya.CGuadalquivir_EstSalud"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CGuadalquivir_EstSalud/mdmaya:CGuadalquivir_EstSalud.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13948
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director de la Cuenca Río Guadalquivir - Salud, Bolivia

Muestra la ubicación de Centros de Salud ubicados en el área del Plan Director de la Cuenca del Río Guadalquivir. Diferencia entre postas de primer nivel, centros de segundo nivel y hospitales de tercer nivel. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CGuadalquivir_EstSalud`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CGuadalquivir_EstSalud`](https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_EstSalud)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CGuadalquivir_EstSalud) (`https://archive.org/details/geobolivia_mdmaya.CGuadalquivir_EstSalud`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
