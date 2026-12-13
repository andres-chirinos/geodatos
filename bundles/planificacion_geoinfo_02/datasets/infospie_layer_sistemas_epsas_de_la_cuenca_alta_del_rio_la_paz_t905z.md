---
type: "Dataset"
title: "Sistemas EPSAS de la Cuenca Alta del rio La Paz"
description: "El mapa presenta la ubicación de sistemas EPSAS en La Paz, esta información fue generada en el marco del Plan Director de la Cuenca Alta del rio La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z/metadata.json"
    title: "Metadatos de infospie:layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas EPSAS de la Cuenca Alta del rio La Paz"
    alt_label:
      - "infospie:layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 148977
      sha256: "1f609f2d3eb17a9c70e834323ca2cc9e775e5f14630bdd9de73e05d94c6c0882"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 420952
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 78240
      sha256: "2e6090816d8964b3e13685c75d0275afdb3fc37055ba339661a7f31ba65e34dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.186667, -16.7123, -67.990067, -16.428617]
---

# Sistemas EPSAS de la Cuenca Alta del rio La Paz

El mapa presenta la ubicación de sistemas EPSAS en La Paz, esta información fue generada en el marco del Plan Director de la Cuenca Alta del rio La Paz.

## Ficha técnica

- **Capa original:** `infospie:layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.186667, -16.7123, -67.990067, -16.428617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sistemas_epsas_de_la_cuenca_alta_d_608759935dc3`).
[^metadata]: Metadatos de infospie:layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sistemas_epsas_de_la_cuenca_alta_del_rio_la_paz_t905z/datapackage.json`).
