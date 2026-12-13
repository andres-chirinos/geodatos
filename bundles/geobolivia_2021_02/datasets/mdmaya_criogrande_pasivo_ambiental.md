---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Pasivos Ambientales, Bolivia"
description: "Muestra la cobertura con información georreferenciada de los pasivos ambientales ubicadas en el área del Plan Director de la Cuenca del Río Grande producto de la actividad minera. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CRioGrande_Pasivo_Ambiental"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_Pasivo_Ambiental)"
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
      es: "Plan Director de la Cuenca Río Grande - Pasivos Ambientales, Bolivia"
    alt_label:
      - "mdmaya:CRioGrande_Pasivo_Ambiental"
      - "geobolivia_mdmaya.CRioGrande_Pasivo_Ambiental"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CRioGrande_Pasivo_Ambiental/mdmaya:CRioGrande_Pasivo_Ambiental.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31423
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plan Director de la Cuenca Río Grande - Pasivos Ambientales, Bolivia

Muestra la cobertura con información georreferenciada de los pasivos ambientales ubicadas en el área del Plan Director de la Cuenca del Río Grande producto de la actividad minera. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CRioGrande_Pasivo_Ambiental`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CRioGrande_Pasivo_Ambiental`](https://archive.org/details/geobolivia_mdmaya.CRioGrande_Pasivo_Ambiental)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CRioGrande_Pasivo_Ambiental) (`https://archive.org/details/geobolivia_mdmaya.CRioGrande_Pasivo_Ambiental`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
