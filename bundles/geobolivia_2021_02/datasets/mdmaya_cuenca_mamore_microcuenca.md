---
type: "Dataset"
title: "Cuenca Río Mamoré - Microcuencas Bolivia 2019"
description: "Muestra el límite de las 81 Microcuencas que conforman la Cuenca del Río Mamoré ubicada en los departamentos: Beni, Cochabamba, Santa Cruz, Potosí y Chuquisaca, con una superficie aproximada de 234.738,16 Km2, a escala 1:250.000. Esta Cuenca es parte de la Cuenca del Amazonas. Información obtenida…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.Cuenca_Mamore_Microcuenca"
    title: "Ítem archivado en Archive.org (mdmaya.Cuenca_Mamore_Microcuenca)"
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
      es: "Cuenca Río Mamoré - Microcuencas Bolivia 2019"
    alt_label:
      - "mdmaya:Cuenca_Mamore_Microcuenca"
      - "mdmaya.Cuenca_Mamore_Microcuenca"
  distributions:
    - ref: "https://archive.org/download/mdmaya.Cuenca_Mamore_Microcuenca/mdmaya:Cuenca_Mamore_Microcuenca.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25031663
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Río Mamoré - Microcuencas Bolivia 2019

Muestra el límite de las 81 Microcuencas que conforman la Cuenca del Río Mamoré ubicada en los departamentos: Beni, Cochabamba, Santa Cruz, Potosí y Chuquisaca, con una superficie aproximada de 234.738,16 Km2, a escala 1:250.000. Esta Cuenca es parte de la Cuenca del Amazonas. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019.

## Ficha técnica

- **Capa original:** `mdmaya:Cuenca_Mamore_Microcuenca`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.Cuenca_Mamore_Microcuenca`](https://archive.org/details/mdmaya.Cuenca_Mamore_Microcuenca)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.Cuenca_Mamore_Microcuenca) (`https://archive.org/details/mdmaya.Cuenca_Mamore_Microcuenca`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
