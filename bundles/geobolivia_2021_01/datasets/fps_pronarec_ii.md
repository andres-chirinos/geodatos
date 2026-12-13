---
type: "Dataset"
title: "Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia, 2017"
description: "Localización de los proyectos de riego del Programa PRONAREC ejecutados a través del FPS, en el territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fps.PRONAREC_II"
    title: "Ítem archivado en Archive.org (geobolivia_fps.PRONAREC_II)"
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
      es: "Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia, 2017"
    alt_label:
      - "fps:PRONAREC_II"
      - "geobolivia_fps.PRONAREC_II"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fps.PRONAREC_II/fps:PRONAREC_II.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26392
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia, 2017

Localización de los proyectos de riego del Programa PRONAREC ejecutados a través del FPS, en el territorio nacional.

## Ficha técnica

- **Capa original:** `fps:PRONAREC_II`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fps.PRONAREC_II`](https://archive.org/details/geobolivia_fps.PRONAREC_II)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fps.PRONAREC_II) (`https://archive.org/details/geobolivia_fps.PRONAREC_II`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
