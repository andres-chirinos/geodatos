---
type: "Dataset"
title: "Microcuencas - Cuenca Río Rocha, Bolivia"
description: "Muestra las microcuencas que conforman la Cuenca del Río Rocha, que se encuentra en el departamento de Cochabamba, a escala 1:250.000, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRocha_Microcuencas"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRocha_Microcuencas)"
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
      es: "Microcuencas - Cuenca Río Rocha, Bolivia"
    alt_label:
      - "mdmaya:CRocha_Microcuencas"
      - "geobolivia_mdmaya.CRocha_Microcuencas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRocha_Microcuencas/mdmaya:CRocha_Microcuencas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1423449
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Microcuencas - Cuenca Río Rocha, Bolivia

Muestra las microcuencas que conforman la Cuenca del Río Rocha, que se encuentra en el departamento de Cochabamba, a escala 1:250.000, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CRocha_Microcuencas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRocha_Microcuencas`](https://archive.org/details/geobolivia_mdmaya.CRocha_Microcuencas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRocha_Microcuencas) (`https://archive.org/details/geobolivia_mdmaya.CRocha_Microcuencas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
