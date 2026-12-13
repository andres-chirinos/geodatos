---
type: "Dataset"
title: "layer_puertos_nacionales_hk3k9i"
description: "Capa vectorial infospie:layer_puertos_nacionales_hk3k9i de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_nacionales_hk3k9i/metadata.json"
    title: "Metadatos de infospie:layer_puertos_nacionales_hk3k9i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_nacionales_hk3k9i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_puertos_nacionales_hk3k9i"
    alt_label:
      - "infospie:layer_puertos_nacionales_hk3k9i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8077
      sha256: "a5b88fdccea9c689600c4f6249852f379efbc539435577a3593d619b797005f2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19408
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26366
      sha256: "19f46f32ab68534560d6a75fd78ba8c72bc05dcc59f9878753386bfb1f26247a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_nacionales_hk3k9i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_nacionales_hk3k9i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_nacionales_hk3k9i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.2227, -22.733, -57.5913, -9.7122]
---

# layer_puertos_nacionales_hk3k9i

Capa vectorial infospie:layer_puertos_nacionales_hk3k9i de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_puertos_nacionales_hk3k9i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-69.2227, -22.733, -57.5913, -9.7122]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_nacionales_hk3k9i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puertos_nacionales_hk3k9i`).
[^metadata]: Metadatos de infospie:layer_puertos_nacionales_hk3k9i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_nacionales_hk3k9i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puertos_nacionales_hk3k9i/datapackage.json`).
