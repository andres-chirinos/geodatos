---
type: "Dataset"
title: "Plan general de manejo forestal - PGMF Bolivia_ 2012"
description: "La presente información geográfica muestra los planes generales de manejo forestal ( PGMF ) de Bolivia, instrumento que documenta las directrices para realizar un adecuado manejo forestal, indica cuanta madera hay, cuanto se puede extraer sosteniblemente, como hacerlo y que se debe hacer para repon…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pgmf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pgmf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgmf/metadata.json"
    title: "Metadatos de geonode:pgmf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgmf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan general de manejo forestal - PGMF Bolivia_ 2012"
    alt_label:
      - "geonode:pgmf"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pgmf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pgmf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 917859
      sha256: "7fd83cdc0e1076354c9507cbb88abc63b66ab2192181331b6ee18e41dbfb70e8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pgmf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2352419
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pgmf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 216123
      sha256: "df07c47eef507fd1327e62959759b851adf95ebdd9b015e6928f3f261b303321"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgmf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgmf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgmf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.48331, -22.347644, -57.55972, -9.836915]
---

# Plan general de manejo forestal - PGMF Bolivia_ 2012

La presente información geográfica muestra los planes generales de manejo forestal ( PGMF ) de Bolivia, instrumento que documenta las directrices para realizar un adecuado manejo forestal, indica cuanta madera hay, cuanto se puede extraer sosteniblemente, como hacerlo y que se debe hacer para reponer lo extraído. Información actualizada y supervisada por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT ) hasta junio de 2012.

## Ficha técnica

- **Capa original:** `geonode:pgmf`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pgmf`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pgmf)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1990
- **Extensión WGS84:** `[-69.48331, -22.347644, -57.55972, -9.836915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgmf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pgmf) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pgmf`).
[^metadata]: Metadatos de geonode:pgmf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgmf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgmf/datapackage.json`).
