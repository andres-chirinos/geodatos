---
type: "Dataset"
title: "Radiobases de telefonia movil de ENTEL 2012"
description: "Localización de radiobases de telefonia movil a nivel nacional de la Empresa Nacional de Telecomunicaciones ENTEL 2012"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_att.entel2012"
    title: "Ítem archivado en Archive.org (geobolivia_att.entel2012)"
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
      es: "Radiobases de telefonia movil de ENTEL 2012"
    alt_label:
      - "att:entel2012"
      - "geobolivia_att.entel2012"
  distributions:
    - ref: "https://archive.org/download/geobolivia_att.entel2012/att:entel2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 909424
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Radiobases de telefonia movil de ENTEL 2012

Localización de radiobases de telefonia movil a nivel nacional de la Empresa Nacional de Telecomunicaciones ENTEL 2012

## Ficha técnica

- **Capa original:** `att:entel2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_att.entel2012`](https://archive.org/details/geobolivia_att.entel2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_att.entel2012) (`https://archive.org/details/geobolivia_att.entel2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
