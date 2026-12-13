---
type: "Dataset"
title: "registros_accidentes_en_carreteras_"
description: "Capa vectorial geonode:registros_accidentes_en_carreteras_ de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registros_accidentes_en_carreteras/metadata.json"
    title: "Metadatos de geonode:registros_accidentes_en_carreteras_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registros_accidentes_en_carreteras/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "registros_accidentes_en_carreteras_"
    alt_label:
      - "geonode:registros_accidentes_en_carreteras_"
      - "geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 124936
      sha256: "d085af4ea6991b19729b92aaa8de703d484c0e6e28fe117570cd98e2d3fac7a4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2573093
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registros_accidentes_en_carreteras/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registros_accidentes_en_carreteras/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registros_accidentes_en_carreteras/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.127267, -22.73512, -59.552394, -11.026962]
---

# registros_accidentes_en_carreteras_

Capa vectorial geonode:registros_accidentes_en_carreteras_ de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:registros_accidentes_en_carreteras_`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4641
- **Extensión WGS84:** `[-69.127267, -22.73512, -59.552394, -11.026962]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registros_accidentes_en_carreteras/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_registros_accidentes_en_carreteras`).
[^metadata]: Metadatos de geonode:registros_accidentes_en_carreteras_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registros_accidentes_en_carreteras/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_registros_accidentes_en_carreteras/datapackage.json`).
