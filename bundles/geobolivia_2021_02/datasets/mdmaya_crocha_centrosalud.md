---
type: "Dataset"
title: "Centros de Salud - Cuenca Río Rocha, Bolivia"
description: "Localización de los 146 centros de salud que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, los tipos son: Centro de Salud, Centro con Camas, Puesto de Salud, Hospital de 2do. nivel, Hospital de 3er. nivel, Instituto Especializado. Dato del Viceministerio de Recursos Hídricos…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CRocha_CentroSalud"
    title: "Ítem archivado en Archive.org (mdmaya.CRocha_CentroSalud)"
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
      es: "Centros de Salud - Cuenca Río Rocha, Bolivia"
    alt_label:
      - "mdmaya:CRocha_CentroSalud"
      - "mdmaya.CRocha_CentroSalud"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CRocha_CentroSalud/mdmaya:CRocha_CentroSalud.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46417
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Centros de Salud - Cuenca Río Rocha, Bolivia

Localización de los 146 centros de salud que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, los tipos son: Centro de Salud, Centro con Camas, Puesto de Salud, Hospital de 2do. nivel, Hospital de 3er. nivel, Instituto Especializado. Dato del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2016, a escala 1:250.000.

## Ficha técnica

- **Capa original:** `mdmaya:CRocha_CentroSalud`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CRocha_CentroSalud`](https://archive.org/details/mdmaya.CRocha_CentroSalud)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CRocha_CentroSalud) (`https://archive.org/details/mdmaya.CRocha_CentroSalud`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
