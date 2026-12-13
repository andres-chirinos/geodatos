---
type: "Dataset"
title: "layer_puertos_secos_qxf6s"
description: "Capa vectorial infospie:layer_puertos_secos_qxf6s de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_secos_qxf6s/metadata.json"
    title: "Metadatos de infospie:layer_puertos_secos_qxf6s en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_secos_qxf6s/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_puertos_secos_qxf6s"
    alt_label:
      - "infospie:layer_puertos_secos_qxf6s"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2784
      sha256: "efacdadce222adc4dc1d41d81a5b969d1aaeb7e9ff091a157fedb792396a9a68"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2437
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19901
      sha256: "74fa689b1fc1d5ec6e6062cb2e1b2ebeb7e54944fa5d569736dfed65218c3291"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_secos_qxf6s/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_secos_qxf6s/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_secos_qxf6s/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.03182, -21.2, -57.70413, -16.52]
---

# layer_puertos_secos_qxf6s

Capa vectorial infospie:layer_puertos_secos_qxf6s de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_puertos_secos_qxf6s`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.03182, -21.2, -57.70413, -16.52]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_secos_qxf6s/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_secos_qxf6s`).
[^metadata]: Metadatos de infospie:layer_puertos_secos_qxf6s en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_secos_qxf6s/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_secos_qxf6s/datapackage.json`).
