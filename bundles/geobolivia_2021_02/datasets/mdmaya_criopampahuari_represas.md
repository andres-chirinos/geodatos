---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Represas, Bolivia"
description: "Muestra la ubicación espacial de las represas que se encuentran dentro de la cuenca, Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioPampaHuari_Represas"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioPampaHuari_Represas)"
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
      es: "Plan Director Cuenca Río Pampa Huari - Represas, Bolivia"
    alt_label:
      - "mdmaya:CRioPampaHuari_Represas"
      - "geobolivia_mdmaya.CRioPampaHuari_Represas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioPampaHuari_Represas/mdmaya:CRioPampaHuari_Represas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12415
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director Cuenca Río Pampa Huari - Represas, Bolivia

Muestra la ubicación espacial de las represas que se encuentran dentro de la cuenca, Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `mdmaya:CRioPampaHuari_Represas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioPampaHuari_Represas`](https://archive.org/details/geobolivia_mdmaya.CRioPampaHuari_Represas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioPampaHuari_Represas) (`https://archive.org/details/geobolivia_mdmaya.CRioPampaHuari_Represas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
