---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Zonas de Inundación, Bolivia"
description: "muestra la georreferenciación de las diferentes zonas de Inundación ubicadas en el área del Plan Director del Río Grande, establece una tipología de zonas: planicie de inundación ocasional, de ocasional a estacional, de inundación permanente, torrenteras, zonas de riesgo alto, medio y bajo. Dato de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioGrande_Inundacion"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_Inundacion)"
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
      es: "Plan Director de la Cuenca Río Grande - Zonas de Inundación, Bolivia"
    alt_label:
      - "mdmaya:CRioGrande_Inundacion"
      - "geobolivia_mdmaya.CRioGrande_Inundacion"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioGrande_Inundacion/mdmaya:CRioGrande_Inundacion.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5451832
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director de la Cuenca Río Grande - Zonas de Inundación, Bolivia

muestra la georreferenciación de las diferentes zonas de Inundación ubicadas en el área del Plan Director del Río Grande, establece una tipología de zonas: planicie de inundación ocasional, de ocasional a estacional, de inundación permanente, torrenteras, zonas de riesgo alto, medio y bajo. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CRioGrande_Inundacion`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioGrande_Inundacion`](https://archive.org/details/geobolivia_mdmaya.CRioGrande_Inundacion)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_Inundacion) (`https://archive.org/details/geobolivia_mdmaya.CRioGrande_Inundacion`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
