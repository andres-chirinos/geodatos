---
type: "Dataset"
title: "Vacunación COVID-19 - Primera Dosis (2023)"
description: "El mapa presenta las vacunas aplicadas y cobertura contra COVID19 según municipios (primera dosis)."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/metadata.json"
    title: "Metadatos de infospie:layer_vacunacion_covid19__primera_dosis_2023_7juvjj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vacunación COVID-19 - Primera Dosis (2023)"
    alt_label:
      - "infospie:layer_vacunacion_covid19__primera_dosis_2023_7juvjj"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7553571
      sha256: "8a66ddbed6e1d570079fa8e9fd8461dce9b424bee0c347247de329d52d1f3602"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25245547
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2051175
      sha256: "a032b47971a75fa1fec9c7260c5bfb9c122a9789e9aa177cb7b852e3eda86039"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Vacunación COVID-19 - Primera Dosis (2023)

El mapa presenta las vacunas aplicadas y cobertura contra COVID19 según municipios (primera dosis).

## Ficha técnica

- **Capa original:** `infospie:layer_vacunacion_covid19__primera_dosis_2023_7juvjj`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 349
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj`).
[^metadata]: Metadatos de infospie:layer_vacunacion_covid19__primera_dosis_2023_7juvjj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_primera_dosis_2023_7juvjj/datapackage.json`).
