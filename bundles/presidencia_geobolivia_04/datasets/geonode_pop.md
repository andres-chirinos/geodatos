---
type: "Dataset"
title: "Planes de ordenamiento predial - POP Bolivia_ 2012"
description: "La presente información geográfica muestra los planes de ordenamiento predial (POP) realizados en Bolivia, unidades de análisis y gestión que determinan los usos definitivos de la tierra de acuerdo a sus caoacidades de uso y vocación. A su vez se constituyen en instrumentos jurídicos que regulan el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pop"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pop)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pop/metadata.json"
    title: "Metadatos de geonode:pop en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pop/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planes de ordenamiento predial - POP Bolivia_ 2012"
    alt_label:
      - "geonode:pop"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pop"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pop/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2040908
      sha256: "2d29b51f0c5305bcadee311978034b90d83fb82fce4ba31ce07e393ea51d96c0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pop/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5075478
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pop/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 419508
      sha256: "5c1439c6c57caa34a5bfafec5d302f888fbbcdd4da8aaaa0b21db59bbbe1e717"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pop/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pop/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pop/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.494027, -22.241791, -57.578833, -10.459082]
---

# Planes de ordenamiento predial - POP Bolivia_ 2012

La presente información geográfica muestra los planes de ordenamiento predial (POP) realizados en Bolivia, unidades de análisis y gestión que determinan los usos definitivos de la tierra de acuerdo a sus caoacidades de uso y vocación. A su vez se constituyen en instrumentos jurídicos que regulan el uso y función de la tierra para fines de manejo y planificación. Información actualizada y supervisada por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT ) hasta junio de 2012.

## Ficha técnica

- **Capa original:** `geonode:pop`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pop`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pop)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3301
- **Extensión WGS84:** `[-69.494027, -22.241791, -57.578833, -10.459082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pop/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pop) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pop`).
[^metadata]: Metadatos de geonode:pop en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pop/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pop/datapackage.json`).
