---
type: "Dataset"
title: "Vacunación COVID-19 - Tercera Dosis (2023)"
description: "El mapa presenta las vacunas aplicadas y cobertura contra COVID19 según municipios (tercera dosis)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/metadata.json"
    title: "Metadatos de infospie:layer_vacunacion_covid19__tercera_dosis_2023_hv3yl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vacunación COVID-19 - Tercera Dosis (2023)"
    alt_label:
      - "infospie:layer_vacunacion_covid19__tercera_dosis_2023_hv3yl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7553601
      sha256: "36d062afdddeb809db253bba537cfc2a486d76458b2075c039e69733ecfe1311"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25245198
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2050859
      sha256: "30cf8b7b46b781abadf4113d48f12ba3b8771e50528c4ff62da63e7efbdb43b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Vacunación COVID-19 - Tercera Dosis (2023)

El mapa presenta las vacunas aplicadas y cobertura contra COVID19 según municipios (tercera dosis).

## Ficha técnica

- **Capa original:** `infospie:layer_vacunacion_covid19__tercera_dosis_2023_hv3yl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 349
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl`).
[^metadata]: Metadatos de infospie:layer_vacunacion_covid19__tercera_dosis_2023_hv3yl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vacunacion_covid19_tercera_dosis_2023_hv3yl/datapackage.json`).
