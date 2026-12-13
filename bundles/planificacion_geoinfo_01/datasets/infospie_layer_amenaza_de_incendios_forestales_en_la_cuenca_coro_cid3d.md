---
type: "Dataset"
title: "Amenaza de incendios forestales en la Cuenca Coroico"
description: "El mapa muestra la amenaza de incendios forestales en la Cuenca Coroico. Los incendios forestales son una amenaza recurrente, especialmente en la temporada seca, y pueden ser provocados por actividades humanas como la agricultura o la expansión de pastizales. Estos incendios no solo destruyen grand…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de incendios forestales en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 463943
      sha256: "ce974b5ba59697dbaab84a9dd37498eec24a2a26eaf8b56391c58f1731f90900"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2364943
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 321075
      sha256: "feaef143fc896ee267bfb2688354595507a1025cbb2710526cda27da7e1bed0e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.53821, -16.413134, -67.227433, -15.102987]
---

# Amenaza de incendios forestales en la Cuenca Coroico

El mapa muestra la amenaza de incendios forestales en la Cuenca Coroico. Los incendios forestales son una amenaza recurrente, especialmente en la temporada seca, y pueden ser provocados por actividades humanas como la agricultura o la expansión de pastizales. Estos incendios no solo destruyen grandes áreas de bosque, sino que también liberan cantidades significativas de carbono a la atmósfera, afectando la calidad del aire y la salud de las personas. La regeneración de los ecosistemas afectados es un proceso lento, lo que prolonga el impacto negativo sobre la biodiversidad y la economía local

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3263
- **Extensión WGS84:** `[-68.53821, -16.413134, -67.227433, -15.102987]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_incendios_forestales_en_ceed8da9c4b0`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_incendios_forestales_en_la_cuenca_coro_cid3d/datapackage.json`).
