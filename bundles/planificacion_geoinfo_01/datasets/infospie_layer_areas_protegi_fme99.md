---
type: "Dataset"
title: "Áreas Protegidas Municipales"
description: "El mapa presenta zonas geográficas, ubicados dentro de la jurisdicción territorial municipal y declaradas bajo protección perpetua mediante Ordenanza Municipal."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegi_fme99/metadata.json"
    title: "Metadatos de infospie:layer_areas_protegi_fme99 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegi_fme99/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Protegidas Municipales"
    alt_label:
      - "infospie:layer_areas_protegi_fme99"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 232139
      sha256: "b316ba24fa653b250f00c2a0ec5bdf56586acc07e8efa0f5cc653bfca6af56d4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 511393
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37704
      sha256: "9f2a546b1a895f6b1a2a0d5541f3dd081d2e6144125ba3dc3b1a06be1bf58045"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegi_fme99/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegi_fme99/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegi_fme99/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.108359, -20.455687, -59.740255, -10.05946]
---

# Áreas Protegidas Municipales

El mapa presenta zonas geográficas, ubicados dentro de la jurisdicción territorial municipal y declaradas bajo protección perpetua mediante Ordenanza Municipal.

## Ficha técnica

- **Capa original:** `infospie:layer_areas_protegi_fme99`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-69.108359, -20.455687, -59.740255, -10.05946]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegi_fme99/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegi_fme99`).
[^metadata]: Metadatos de infospie:layer_areas_protegi_fme99 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegi_fme99/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegi_fme99/datapackage.json`).
