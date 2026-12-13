---
type: "Dataset"
title: "Plantas de Generación Eléctrica 2016"
description: "Localiza las diferentes plantas de generacion de electricidad en el pais, datos elaborados hasta marzo 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.plantas_generacion"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.plantas_generacion)"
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
      es: "Plantas de Generación Eléctrica 2016"
    alt_label:
      - "autoridadelectricidad:plantas_generacion"
      - "geobolivia_autoridadelectricidad.plantas_generacion"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.plantas_generacion/autoridadelectricidad:plantas_generacion.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 35395
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plantas de Generación Eléctrica 2016

Localiza las diferentes plantas de generacion de electricidad en el pais, datos elaborados hasta marzo 2016.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:plantas_generacion`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.plantas_generacion`](https://archive.org/details/geobolivia_autoridadelectricidad.plantas_generacion)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.plantas_generacion) (`https://archive.org/details/geobolivia_autoridadelectricidad.plantas_generacion`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
