---
type: "Dataset"
title: "MMAYA -PROYECTOS"
description: "Proyectos del Ministerio de Medio Ambiente y Agua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.MAYA_PROYECTOS"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.MAYA_PROYECTOS)"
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
      es: "MMAYA -PROYECTOS"
    alt_label:
      - "mdmaya:MAYA_PROYECTOS"
      - "geobolivia_mdmaya.MAYA_PROYECTOS"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.MAYA_PROYECTOS/mdmaya:MAYA_PROYECTOS.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1126725
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# MMAYA -PROYECTOS

Proyectos del Ministerio de Medio Ambiente y Agua

## Ficha técnica

- **Capa original:** `mdmaya:MAYA_PROYECTOS`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.MAYA_PROYECTOS`](https://archive.org/details/geobolivia_mdmaya.MAYA_PROYECTOS)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.MAYA_PROYECTOS) (`https://archive.org/details/geobolivia_mdmaya.MAYA_PROYECTOS`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
