---
type: "Dataset"
title: "Vacunación COVID-19 - Segunda Dosis (2023)"
description: "El mapa presenta las vacunas aplicadas y cobertura contra COVID19 según municipios (segunda dosis)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/metadata.json"
    title: "Metadatos de infospie:layer_vacunacion_covid19__segunda_dosis_2023_bu0r6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vacunación COVID-19 - Segunda Dosis (2023)"
    alt_label:
      - "infospie:layer_vacunacion_covid19__segunda_dosis_2023_bu0r6"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7553067
      sha256: "08451f638c3f536465fc4fb138a93832c565ce45a7bd0edcb7552cfd5babe4b8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25244570
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2049094
      sha256: "e4b23d99b68ee332254b9ec48dfa4a25ddc0d7f0e77209aa6c868bae505f11e2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Vacunación COVID-19 - Segunda Dosis (2023)

El mapa presenta las vacunas aplicadas y cobertura contra COVID19 según municipios (segunda dosis).

## Ficha técnica

- **Capa original:** `infospie:layer_vacunacion_covid19__segunda_dosis_2023_bu0r6`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 349
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6`).
[^metadata]: Metadatos de infospie:layer_vacunacion_covid19__segunda_dosis_2023_bu0r6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_segunda_dosis_2023_bu0r6/datapackage.json`).
