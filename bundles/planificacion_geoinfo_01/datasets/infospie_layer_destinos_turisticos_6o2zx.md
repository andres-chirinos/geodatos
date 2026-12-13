---
type: "Dataset"
title: "Destinos turísticos"
description: "El mapa presenta la ubicación de los destinos turísticos en territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_destinos_turisticos_6o2zx/metadata.json"
    title: "Metadatos de infospie:layer_destinos_turisticos_6o2zx en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_destinos_turisticos_6o2zx/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Destinos turísticos"
    alt_label:
      - "infospie:layer_destinos_turisticos_6o2zx"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9134
      sha256: "544e16e61d04634e9c6fe30a4b5070c1bbb2579bf61948671ef371a3fdd60210"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27105
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22698
      sha256: "1e77926c8be02f179c29b55134dc65ac32a8efbe87892ef67305ed321b6c1fd1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_destinos_turisticos_6o2zx/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_destinos_turisticos_6o2zx/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_destinos_turisticos_6o2zx/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.173069, -22.828244, -59.191363, -11.0098]
---

# Destinos turísticos

El mapa presenta la ubicación de los destinos turísticos en territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_destinos_turisticos_6o2zx`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 107
- **Extensión WGS84:** `[-69.173069, -22.828244, -59.191363, -11.0098]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_destinos_turisticos_6o2zx/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_destinos_turisticos_6o2zx`).
[^metadata]: Metadatos de infospie:layer_destinos_turisticos_6o2zx en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_destinos_turisticos_6o2zx/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_destinos_turisticos_6o2zx/datapackage.json`).
