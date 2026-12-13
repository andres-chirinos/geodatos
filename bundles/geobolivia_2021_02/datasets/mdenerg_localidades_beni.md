---
type: "Dataset"
title: "Localidades Departamento del Beni, Bolivia 2018"
description: "Muestra las localidades en el departamento del Beni, que están en relación con ENDE del Beni, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a noviembre del 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdenerg.Localidades_Beni"
    title: "Ítem archivado en Archive.org (geobolivia_mdenerg.Localidades_Beni)"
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
      es: "Localidades Departamento del Beni, Bolivia 2018"
    alt_label:
      - "mdenerg:Localidades_Beni"
      - "geobolivia_mdenerg.Localidades_Beni"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdenerg.Localidades_Beni/mdenerg:Localidades_Beni.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 76169
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localidades Departamento del Beni, Bolivia 2018

Muestra las localidades en el departamento del Beni, que están en relación con ENDE del Beni, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a noviembre del 2018.

## Ficha técnica

- **Capa original:** `mdenerg:Localidades_Beni`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdenerg.Localidades_Beni`](https://archive.org/details/geobolivia_mdenerg.Localidades_Beni)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdenerg.Localidades_Beni) (`https://archive.org/details/geobolivia_mdenerg.Localidades_Beni`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
