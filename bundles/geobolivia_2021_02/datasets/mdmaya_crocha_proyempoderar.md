---
type: "Dataset"
title: "Agropecuarios - Cuenca Río Rocha, Bolivia"
description: "Muestra los 141 proyectos agropecuarios realizados en el Cuenca del Río Rocha del departamento de Cochabamba, desde 2011 al 2017, son parte del Programa Empoderar. Información obtenida del del Viceministerio de Recursos Hídricos y Riego, ha agosto del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CRocha_ProyEmpoderar"
    title: "Ítem archivado en Archive.org (mdmaya.CRocha_ProyEmpoderar)"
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
      es: "Agropecuarios - Cuenca Río Rocha, Bolivia"
    alt_label:
      - "mdmaya:CRocha_ProyEmpoderar"
      - "mdmaya.CRocha_ProyEmpoderar"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CRocha_ProyEmpoderar/mdmaya:CRocha_ProyEmpoderar.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 94689
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Agropecuarios - Cuenca Río Rocha, Bolivia

Muestra los 141 proyectos agropecuarios realizados en el Cuenca del Río Rocha del departamento de Cochabamba, desde 2011 al 2017, son parte del Programa Empoderar.  Información obtenida del del Viceministerio de Recursos Hídricos y Riego, ha agosto del 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CRocha_ProyEmpoderar`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CRocha_ProyEmpoderar`](https://archive.org/details/mdmaya.CRocha_ProyEmpoderar)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CRocha_ProyEmpoderar) (`https://archive.org/details/mdmaya.CRocha_ProyEmpoderar`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
