---
type: "Dataset"
title: "layer_sistemas_de_riego_2012_f3osy"
description: "Capa vectorial infospie:layer_sistemas_de_riego_2012_f3osy de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_f3osy/metadata.json"
    title: "Metadatos de infospie:layer_sistemas_de_riego_2012_f3osy en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_f3osy/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sistemas_de_riego_2012_f3osy"
    alt_label:
      - "infospie:layer_sistemas_de_riego_2012_f3osy"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 218437
      sha256: "87252591f5acffa93d11ad4768292123c9a10629abade27f0bfdc982a07a7b8e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1831011
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 156021
      sha256: "bf188d7ffc39f5cedc338458983d8e612a5122ae953b5a0bf2572e78127d0830"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_f3osy/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_f3osy/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_f3osy/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.45, -22.720278, -59.751411, -13.757064]
---

# layer_sistemas_de_riego_2012_f3osy

Capa vectorial infospie:layer_sistemas_de_riego_2012_f3osy de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_sistemas_de_riego_2012_f3osy`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5817
- **Extensión WGS84:** `[-69.45, -22.720278, -59.751411, -13.757064]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_f3osy/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_de_riego_2012_f3osy`).
[^metadata]: Metadatos de infospie:layer_sistemas_de_riego_2012_f3osy en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_f3osy/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_de_riego_2012_f3osy/datapackage.json`).
