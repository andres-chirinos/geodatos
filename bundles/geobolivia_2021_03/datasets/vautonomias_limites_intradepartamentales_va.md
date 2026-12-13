---
type: "Dataset"
title: "Municipios con Ley Delimitación Aprobada, Bolivia 2020"
description: "muestra los municipios que tienen ley de delimitación aprobada en el territorio nacional, corresponde a los límites intradepartamentales del país. Información proporcionada por el Viceministerio de Autonomías que pertenece al Ministerio de la Presidencia en fecha julio del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_vAutonomias.Limites_Intradepartamentales_VA"
    title: "Ítem archivado en Archive.org (geobolivia_vAutonomias.Limites_Intradepartamentales_VA)"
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
      es: "Municipios con Ley Delimitación Aprobada, Bolivia 2020"
    alt_label:
      - "vAutonomias:Limites_Intradepartamentales_VA"
      - "geobolivia_vAutonomias.Limites_Intradepartamentales_VA"
  distributions:
    - ref: "https://archive.org/download/geobolivia_vAutonomias.Limites_Intradepartamentales_VA/vAutonomias:Limites_Intradepartamentales_VA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1333907
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios con Ley Delimitación Aprobada, Bolivia 2020

muestra los municipios que tienen ley de delimitación aprobada en el territorio nacional, corresponde a los límites intradepartamentales del país. Información proporcionada por el Viceministerio de Autonomías que pertenece al Ministerio de la Presidencia en fecha julio del 2020.

## Ficha técnica

- **Capa original:** `vAutonomias:Limites_Intradepartamentales_VA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_vAutonomias.Limites_Intradepartamentales_VA`](https://archive.org/details/geobolivia_vAutonomias.Limites_Intradepartamentales_VA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_vAutonomias.Limites_Intradepartamentales_VA) (`https://archive.org/details/geobolivia_vAutonomias.Limites_Intradepartamentales_VA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
